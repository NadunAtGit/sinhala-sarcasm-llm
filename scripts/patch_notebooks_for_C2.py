"""Addendum K: let notebooks 11 and 12 run on the C2 subset (EVAL = "C2").

Only the lines that choose the subset and the output paths change; the C1 and full-set behaviour is unchanged
(same files, same checks). Every replacement must match exactly once, or nothing is written.
Run from the repository root:  python scripts/patch_notebooks_for_C2.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EDITS = {
    "notebooks/11_test_runs.ipynb": [
        ('assert EVAL in ("C1", "full"), EVAL',
         'assert EVAL in ("C1", "C2", "full"), EVAL'),
        ('if MODE == "test" and EVAL == "C1":                      # addendum J: cost-limited subset\n'
         '    C1_META = json.loads((ROOT / "results" / "eval_set_C1.json").read_text(encoding="utf-8"))\n'
         '    _c1 = ROOT / "data" / "eval_sets" / "test_C1.txt"\n'
         '    checks["addendum J (C1) file hash"] = sha(ROOT / "results" / "pilot_rules_addendum_J_2026-11-26.md") == C1_META["addendum_sha256_16"]\n'
         '    checks["C1 id file unchanged since drawn"] = _c1.exists() and hashlib.sha256(_c1.read_bytes()).hexdigest() == C1_META["ids_sha256"]',
         'if MODE == "test" and EVAL in ("C1", "C2"):              # addendum J (C1) / addendum K (C2): test subsets\n'
         '    C1_META = json.loads((ROOT / "results" / f"eval_set_{EVAL}.json").read_text(encoding="utf-8"))   # meta of the chosen subset\n'
         '    _c1 = ROOT / "data" / "eval_sets" / f"test_{EVAL}.txt"\n'
         '    checks[f"addendum ({EVAL}) file hash"] = sha(ROOT / C1_META["rule"]) == C1_META["addendum_sha256_16"]\n'
         '    checks[f"{EVAL} id file unchanged since drawn"] = _c1.exists() and hashlib.sha256(_c1.read_bytes()).hexdigest() == C1_META["ids_sha256"]'),
        ('    if EVAL == "C1":                                   # addendum J: same run folders, subset of rows\n'
         '        _ids = set((ROOT / "data" / "eval_sets" / "test_C1.txt").read_text(encoding="utf-8").split())',
         '    if EVAL in ("C1", "C2"):                           # addenda J/K: same run folders, subset of rows\n'
         '        _ids = set((ROOT / "data" / "eval_sets" / f"test_{EVAL}.txt").read_text(encoding="utf-8").split())'),
        ('out_dir = ROOT / "results" / "test_outputs"; out_dir.mkdir',
         'out_dir = ROOT / "results" / ("test_outputs_C2" if EVAL == "C2" else "test_outputs"); out_dir.mkdir'),
        ('(ROOT / "results" / "test_runs_manifest.json").write_text(',
         '(ROOT / "results" / ("test_runs_manifest_C2.json" if EVAL == "C2" else "test_runs_manifest.json")).write_text('),
        ('EVAL = "C1"                  # test mode: "C1" (addendum J subset) or "full" (frozen full test set)',
         'EVAL = "C1"                  # test mode: "C1" (addendum J), "C2" (addendum K) or "full" (frozen full test set)'),
    ],
    "notebooks/12_analysis.ipynb": [
        ('("analysis_C1" if EVAL == "C1" else "analysis")',
         '(f"analysis_{EVAL}" if EVAL in ("C1", "C2") else "analysis")'),
        ('man = json.loads((ROOT / "results" / "test_runs_manifest.json").read_text(',
         'man = json.loads((ROOT / "results" / ("test_runs_manifest_C2.json" if EVAL == "C2" else "test_runs_manifest.json")).read_text('),
        ('elif EVAL == "C1":                                 # addendum J: cost-limited subset\n'
         '    _meta = json.loads((ROOT / "results" / "eval_set_C1.json").read_text(encoding="utf-8"))\n'
         '    _f = ROOT / "data" / "eval_sets" / "test_C1.txt"\n'
         '    assert hashlib.sha256(_f.read_bytes()).hexdigest() == _meta["ids_sha256"], "test_C1.txt changed since it was drawn"',
         'elif EVAL in ("C1", "C2"):                         # addenda J/K: test subsets\n'
         '    _meta = json.loads((ROOT / "results" / f"eval_set_{EVAL}.json").read_text(encoding="utf-8"))\n'
         '    _f = ROOT / "data" / "eval_sets" / f"test_{EVAL}.txt"\n'
         '    assert hashlib.sha256(_f.read_bytes()).hexdigest() == _meta["ids_sha256"], f"test_{EVAL}.txt changed since it was drawn"'),
        ('pd.read_csv(ROOT / "results" / "test_outputs" / f"{c.lower()}_s{s}.csv"',
         'pd.read_csv(ROOT / "results" / ("test_outputs_C2" if EVAL == "C2" else "test_outputs") / f"{c.lower()}_s{s}.csv"'),
        ('EVAL = "C1"           # test mode: "C1" (addendum J subset) or "full"',
         'EVAL = "C1"           # test mode: "C1" (addendum J), "C2" (addendum K) or "full"'),
    ],
}

new = {}
for rel, pairs in EDITS.items():
    path = ROOT / rel
    nb = json.loads(path.read_text(encoding="utf-8"))
    for old, rep in pairs:
        hits = [c for c in nb["cells"] if old in "".join(c["source"])]
        if len(hits) != 1 or "".join(hits[0]["source"]).count(old) != 1:
            sys.exit(f"{rel}: passage not found exactly once (already patched?): {old[:70]!r}")
        src = "".join(hits[0]["source"]).replace(old, rep)
        hits[0]["source"] = src.splitlines(keepends=True)
    new[path] = nb
for path, nb in new.items():
    path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("patched", path.relative_to(ROOT))
