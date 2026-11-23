"""Multi-agent pipeline: L4, L6 (oracle) and the HY1/HY2 resolver — Dev Plan v2 §6, F3 §3.7.3.

Three specialists (literal, incongruity, intent) run IN PARALLEL on the same evidence
(the same retrieved examples and the same note), then a synthesis call reconciles them
into the final schema using the decision procedure.

Failure handling (all recorded, nothing silently fixed):
- an agent reply that does not parse gets ONE repair call; if it still fails, synthesis is
  told that specialist's analysis is unavailable (agent_parse_fail counts these);
- the synthesis reply gets ONE repair call; if it still fails, the item is parse_ok = False
  and counts as wrong in the scorer.
"""
from __future__ import annotations

import asyncio
import json

from ..prompts import Prompts
from ..schemas import AGENT_JUDGEMENTS, parse_agent, parse_final
from .single_pass import build_prediction

DIMENSIONS = ("literal", "incongruity", "intent")
UNAVAILABLE = "(this specialist's analysis is unavailable)"


async def _agent(client, prompts: Prompts, dim: str, item: dict, examples, note, gen: dict, tag: str):
    msgs = prompts.agent(dim, item, examples, note)
    calls = [await client.chat(msgs, tag=f"{tag}-{dim}", **gen)]
    res = parse_agent(calls[-1]["content"], dim)
    if not res.ok:
        allowed = "|".join(AGENT_JUDGEMENTS[dim])
        rep = msgs + [{"role": "assistant", "content": calls[-1]["content"] or "(empty)"},
                      {"role": "user", "content": prompts.agent_repair(dim, allowed, res.error)}]
        calls.append(await client.chat(rep, tag=f"{tag}-{dim}-repair", **gen))
        res2 = parse_agent(calls[-1]["content"], dim)
        res = res2 if res2.ok else res
    return dim, res, calls


async def run_item(client, prompts: Prompts, item: dict, *, condition: str, gen: dict,
                   examples: list[dict] = (), note: str | None = None,
                   retrieved_ids: list[str] | None = None) -> dict:
    results = await asyncio.gather(*(_agent(client, prompts, d, item, examples, note, gen, condition)
                                     for d in DIMENSIONS))
    agent_calls = [c for _, _, cs in results for c in cs]
    for_synth = [{"dimension": d,
                  "text": json.dumps(r.obj.model_dump(), ensure_ascii=False) if r.ok else UNAVAILABLE}
                 for d, r, _ in results]

    msgs = prompts.synthesis(item, for_synth, note)
    calls = [await client.chat(msgs, tag=f"{condition}-synthesis", **gen)]
    res = parse_final(calls[-1]["content"])
    error = ""
    if not res.ok:
        rep = msgs + [{"role": "assistant", "content": calls[-1]["content"] or "(empty)"},
                      {"role": "user", "content": prompts.repair(res.error)}]
        calls.append(await client.chat(rep, tag=f"{condition}-synthesis-repair", **gen))
        res2 = parse_final(calls[-1]["content"])
        if res2.ok:
            res = res2
        else:
            error = f"{res.error} | after repair: {res2.error}"

    allowed = {ex["id"] for ex in examples}
    pred = build_prediction(item["id"], condition, res.obj if res.ok else None, agent_calls + calls,
                            allowed, retrieved_ids, error=error)
    pred["n_synthesis_calls"] = len(calls)
    pred["agent_parse_fail"] = sum(not r.ok for _, r, _ in results)
    for d, r, _ in results:
        pred[f"agent_{d}"] = r.obj.judgement if r.ok else None
        pred[f"agent_{d}_conf"] = r.obj.confidence if r.ok else None
        pred[f"agent_{d}_evidence"] = r.obj.evidence if r.ok else r.error
    pred["note"] = note
    return pred