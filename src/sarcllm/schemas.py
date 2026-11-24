"""Output schemas and robust parsing — Dev Plan v2 §5.3, §13 (test_parse).

Parse failures are never silently fixed: a row that cannot be parsed is returned with
ok=False and counts as wrong in the scorer (and is reported separately).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel, Field, ValidationError, field_validator

Sentiment = Literal["negative", "neutral", "positive"]

_SENT = {"negative": "negative", "neg": "negative", "neutral": "neutral", "neu": "neutral",
         "positive": "positive", "pos": "positive"}
_TRUE = {"true", "yes", "1", "sarcastic", "y"}
_FALSE = {"false", "no", "0", "non-sarcastic", "not sarcastic", "non_sarcastic", "n"}


_ID_CHARS = re.compile(r"[^A-Za-z0-9]")


def coerce_ids(x) -> list[str]:
    """evidence_ids as a clean list of ids (2026-11-24 format fix).

    Accepts a list, a JSON-list string ('[]', '["P1C2"]'), nested lists, or 'P1C2, P3C4'.
    The model sometimes writes an empty list as the string "[]"; before this fix that string
    was stored as a cited id and counted as an invalid citation.
    """
    if x is None:
        return []
    items = x if isinstance(x, (list, tuple)) else [x]
    out: list[str] = []
    for it in items:
        if isinstance(it, (list, tuple)):
            out += coerce_ids(list(it))
            continue
        s = str(it).strip()
        if s.startswith("["):
            try:
                out += coerce_ids(json.loads(s))
                continue
            except json.JSONDecodeError:
                s = s.strip("[]")
        for t in re.split(r"[,;\s]+", s):
            t = _ID_CHARS.sub("", t).upper()
            if t:
                out.append(t)
    return out


def norm_sentiment(v):
    if isinstance(v, str) and v.strip().lower() in _SENT:
        return _SENT[v.strip().lower()]
    return v   # leave invalid values for pydantic to reject


def norm_bool(v):
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)) and v in (0, 1):
        return bool(v)
    if isinstance(v, str):
        s = v.strip().lower()
        if s in _TRUE:
            return True
        if s in _FALSE:
            return False
    return v


class FinalOutput(BaseModel):
    literal_sentiment: Sentiment
    is_sarcastic: bool
    intended_sentiment: Sentiment
    rationale: str = ""
    evidence_ids: list[str] = Field(default_factory=list)

    @field_validator("literal_sentiment", "intended_sentiment", mode="before")
    @classmethod
    def _sent(cls, v):
        return norm_sentiment(v)

    @field_validator("is_sarcastic", mode="before")
    @classmethod
    def _bool(cls, v):
        return norm_bool(v)

    @field_validator("evidence_ids", mode="before")
    @classmethod
    def _ids(cls, v):
        return coerce_ids(v)


class AgentOutput(BaseModel):
    dimension: str
    judgement: str
    confidence: float = Field(ge=0, le=1)
    evidence: str | list[str] = ""

    @field_validator("evidence", mode="before")
    @classmethod
    def _ev(cls, v):
        return "; ".join(map(str, v)) if isinstance(v, list) else ("" if v is None else str(v))


AGENT_JUDGEMENTS = {"literal": ("negative", "neutral", "positive"),
                    "intent": ("negative", "neutral", "positive"),
                    "incongruity": ("incongruent", "congruent")}
_INCONG = {"incongruent": "incongruent", "incongruous": "incongruent", "incongruity": "incongruent",
           "clash": "incongruent", "congruent": "congruent", "congruous": "congruent", "no clash": "congruent"}


def norm_judgement(dimension: str, v):
    if not isinstance(v, str):
        return v
    s = v.strip().lower()
    return _INCONG.get(s, s) if dimension == "incongruity" else _SENT.get(s, s)


@dataclass
class ParseResult:
    ok: bool
    obj: BaseModel | None
    error: str = ""


_FENCE = re.compile(r"```(?:json)?\s*(.*?)```", re.S)


def extract_json(text: str) -> dict:
    """First JSON object in `text`: handles code fences and leading/trailing prose."""
    if not text or not text.strip():
        raise ValueError("empty response")
    m = _FENCE.search(text)
    if m:
        text = m.group(1)
    start = text.find("{")
    if start < 0:
        raise ValueError("no JSON object found")
    depth, in_str, esc = 0, False, False
    for i, ch in enumerate(text[start:], start):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return json.loads(text[start:i + 1])
    raise ValueError("unbalanced JSON object (truncated output?)")


def _parse(text: str, model: type[BaseModel]) -> ParseResult:
    try:
        return ParseResult(True, model.model_validate(extract_json(text)))
    except (ValueError, json.JSONDecodeError, ValidationError) as e:
        return ParseResult(False, None, f"{type(e).__name__}: {str(e)[:200]}")


def parse_final(text: str) -> ParseResult:
    return _parse(text, FinalOutput)


def parse_agent(text: str, dimension: str) -> ParseResult:
    """Agent reply for one dimension; judgement must be one of AGENT_JUDGEMENTS[dimension]."""
    try:
        d = extract_json(text)
        d["dimension"] = dimension
        d["judgement"] = norm_judgement(dimension, d.get("judgement"))
        obj = AgentOutput.model_validate(d)
        if obj.judgement not in AGENT_JUDGEMENTS[dimension]:
            raise ValueError(f"judgement {obj.judgement!r} not in {AGENT_JUDGEMENTS[dimension]}")
        return ParseResult(True, obj)
    except (ValueError, json.JSONDecodeError, ValidationError) as e:
        return ParseResult(False, None, f"{type(e).__name__}: {str(e)[:200]}")