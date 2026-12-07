"""Addendum K (prompt ablation): build prompts_B/ and prompts_C/ from the frozen prompts/.

A = the frozen prompts (unchanged). B = guideline-aligned: the fixed inversion rule is removed.
C = B's principle plus explicit target and stance reasoning before the intended sentiment.
Only the passages listed below change; every other template is copied byte for byte.
The frozen prompts/ folder is never written. Run from the repository root:
    python scripts/make_ablation_prompts.py
Writes prompts_B/, prompts_C/ and results/ablation_prompts.json (refuses to overwrite).
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from sarcllm.prompts import Prompts  # noqa: E402

FROZEN = json.loads((ROOT / "FROZEN.json").read_text(encoding="utf-8"))
SRC = ROOT / "prompts"
assert Prompts(SRC).version() == FROZEN["prompt_version"], "prompts/ differs from the frozen version: stop"

RULE_A = ("3. Derive the intended sentiment from steps 1 and 2. If the comment is not sarcastic, the intended sentiment "
          "equals the literal sentiment. If it is sarcastic, the intended sentiment is typically the inverse of the literal "
          "sentiment. A sarcastic comment whose literal sentiment is neutral keeps neutral as its intended sentiment.")
AGENT_RULE_A = ("For a sarcastic comment it is the polarity of the intended meaning (positive wording used to criticise is "
                "negative). A sarcastic comment whose literal sentiment is neutral stays neutral.")
INTENT_A = ("Decide the writer's intended sentiment towards the subject of the post, following the label definitions exactly "
            "(sarcastic praise is usually negative; a sarcastic comment with neutral literal sentiment stays neutral; "
            "playful teasing can be positive).\nReturn JSON: {\"intended_sentiment\"")
SCHEMA_SYSTEM_A = ' "is_sarcastic": true|false,\n "intended_sentiment"'
SCHEMA_SYN_A = '"is_sarcastic": true|false, "intended_sentiment"'

VARIANTS = {
    "B": {
        "_rules.md.j2": [(RULE_A,
            "3. Decide the intended sentiment: the polarity of the writer's actual intended meaning once sarcasm is "
            "accounted for. If the comment is not sarcastic, the intended sentiment equals the literal sentiment. If it is "
            "sarcastic, judge the intended sentiment from what the writer actually means in this context; do not derive it "
            "from the literal sentiment by a fixed rule. A sarcastic comment can have a negative, neutral or positive "
            "intended sentiment.")],
        "_agent_rules.md.j2": [(AGENT_RULE_A,
            "For a sarcastic comment it is the polarity of the writer's actual intended meaning in this context; it is not "
            "derived from the literal sentiment by a fixed rule and can be negative, neutral or positive.")],
        "agents/intent.md.j2": [(INTENT_A,
            "Decide the writer's intended sentiment, following the label definitions exactly: judge what the writer "
            "actually means in this context, not a fixed rule applied to the literal wording.\n"
            "Return JSON: {\"intended_sentiment\"")],
    },
    "C": {
        "_rules.md.j2": [(RULE_A,
            "3. Decide the intended sentiment. If the comment is not sarcastic, the intended sentiment equals the literal "
            "sentiment. If it is sarcastic, reason in three steps: (a) identify the TARGET of the remark (the person, group, "
            "object or situation it is about); (b) judge the writer's STANCE toward that target, using the caption and the "
            "cultural context: against, neutral or in favour; (c) the intended sentiment is the polarity of that stance "
            "(against = negative, neutral = neutral, in favour = positive). Do not derive it from the literal sentiment by "
            "a fixed rule.")],
        "system.md.j2": [(SCHEMA_SYSTEM_A,
            ' "is_sarcastic": true|false,\n "target": "what the comment is about, as a short phrase",\n'
            ' "stance": "against|neutral|in favour",\n "intended_sentiment"')],
        "_agent_rules.md.j2": [(AGENT_RULE_A,
            "For a sarcastic comment it is the polarity of the writer's stance toward the target of the remark (against = "
            "negative, neutral = neutral, in favour = positive); it is not derived from the literal sentiment by a fixed rule.")],
        "agents/intent.md.j2": [(INTENT_A,
            "Identify the target of the comment (the person, group, object or situation it is about), judge the writer's "
            "stance toward that target (against, neutral or in favour) using the post and the cultural context, and give the "
            "intended sentiment as the polarity of that stance, following the label definitions exactly.\n"
            "Return JSON: {\"target\": \"<short phrase>\", \"stance\": \"against|neutral|in favour\", \"intended_sentiment\"")],
        "agents/synthesis.md.j2": [(SCHEMA_SYN_A,
            '"is_sarcastic": true|false, "target": "<short phrase>", "stance": "against|neutral|in favour", '
            '"intended_sentiment"')],
    },
}

out_json = ROOT / "results" / "ablation_prompts.json"
if out_json.exists():
    sys.exit(f"{out_json} exists: the ablation prompts are already built and recorded; do not rebuild")

record = {"source_prompt_version": FROZEN["prompt_version"], "variants": {}}
for name, edits in VARIANTS.items():
    dst = ROOT / f"prompts_{name}"
    assert not dst.exists(), f"{dst} exists: delete it only if it was never used for a run"
    shutil.copytree(SRC, dst)
    for rel, pairs in edits.items():
        p = dst / rel
        text = p.read_bytes().decode("utf-8")
        for old, new in pairs:
            assert text.count(old) == 1, f"{name}/{rel}: passage not found exactly once: {old[:60]!r}"
            text = text.replace(old, new)
        p.write_bytes(text.encode("utf-8"))                      # UTF-8, no BOM, LF kept
    full = " ".join(f.read_text(encoding="utf-8") for f in sorted(dst.rglob("*.j2")))
    assert "typically the inverse" not in full and "sarcastic praise is usually negative" not in full, f"{name}: rule A left"
    assert "positive wording used to criticise is negative" not in full, f"{name}: rule A left"
    Prompts(dst).system()                                        # renders, or raises
    record["variants"][name] = {"dir": f"prompts_{name}", "version": Prompts(dst).version(),
                                "changed_files": sorted(edits),
                                "sha256_16": {rel: hashlib.sha256((dst / rel).read_bytes()).hexdigest()[:16] for rel in sorted(edits)}}
    print(f"prompts_{name}: version {record['variants'][name]['version']} · changed {sorted(edits)}")

assert Prompts(SRC).version() == FROZEN["prompt_version"], "prompts/ changed while building: stop"
out_json.write_text(json.dumps(record, indent=2), encoding="utf-8")
print("wrote", out_json.relative_to(ROOT), "· frozen prompts/ unchanged:", FROZEN["prompt_version"])
