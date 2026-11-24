# Addendum to the pilot decision rules
Written 2026-11-24, before any pilot run under the final prompt versions (the only earlier pilot attempt,
runs/runs_archive_2026-11-24/l1_val_pilot300, was stopped with 0 predictions). Complements results/pilot_rules.md
(written 2026-11-23T20:01), which is not changed.

A. Option B (rule 6) uses the existing data/eval_sets/test_optB.txt (fixed 2026-11-21 in notebook 01, seed 42:
   all 2,277 gold-sarcastic test comments + 2,277 non-sarcastic), not a new sample with seed 2026.
B. H4: primary encoder gain = E2 − E3 (exp9 − exp8, architecture-matched); secondary = E2 − E1 (exp9 − exp6).
   E2 − E1 was computed first (2026-11-23, seeds 42/43); E2 − E3 was adopted 2026-11-24, before the pilot and
   before any LLM test run. Both are reported in full. All E2 seeds (42, 43, 44) are present.
C. Canonical pipelines: L1–L3 = src/sarcllm/pipelines/single_pass.py; L4, L6, A1 = notebook 07; HY1, HY3 = notebook 08.
   src/sarcllm/pipelines/multi_agent.py is superseded and raises ImportError.
D. A1 (context ablation) = L4 with the caption removed from the target and from every retrieved example
   ("(no caption)"; same retrieval, same templates), run on the 2,277 gold-sarcastic test rows.
E. Decision rules tightened (directional CI bounds, stated in PREREGISTRATION.md §2):
   H1 CI lower bound > 0; H2 penalty CI upper bound < 0 and non-sarcastic CI lower bound > −0.01;
   H3 CI upper bound of (L4 − exp7) detection Macro-F1 < +0.01; H4 CI lower bound of (L6 − L4) − (E2 − E3) > 0
   on the 2,277 gold-sarcastic rows; H5 on pooled gold-sarcastic Neutral + Positive (n = 462), CI upper bound of
   (HY1 − exp7) Negative over-prediction < 0. Holm across H1–H5 within each detector seed.
F. Retrieval split is a variable (SPLIT) in notebooks 07/08; it was hard-coded "val" and would have failed on test.
G. evidence_ids parsing: the model sometimes writes an empty list as the string "[]", which was stored as a cited id;
   fixed by schemas.coerce_ids (format fix, rule 3). Rationale grounding is reported as evidence_rate (answers
   citing >= 1 example) and evidence_valid (among citing answers, all cited ids were shown). evidence_valid means
   "cites only shown examples", not that the example caused the decision.
H. Citing >= 1 shown example is required when examples are shown (system.md.j2, single_pass.md.j2). Decided on
   dev-20 output: with optional citation, 60/60 single-pass answers cited nothing. A first version copied the
   example id "P47C30" from the instruction into 9/20 L1 answers; the example id was removed. Final prompt versions,
   validated on the dev-20 runs: base 35374b1317dc, multi-agent 38a8806d7143, hybrid 41ae8564a50a.

## Point added after the pilot (2026-11-24, before the freeze)
I. L6 runs on test only on the 2,277 gold-sarcastic rows (both eval-set options), not on the whole LLM-alone eval set.
   Decided AFTER the pilot, on cost grounds only (pilot projection: L6 = $9.54 on option B, $14.40 on the full set;
   $4.77 on the gold-sarcastic rows). No registered analysis uses L6 on non-sarcastic rows: H4 is defined on the
   2,277 gold-sarcastic rows and HYo uses L6 only for gold-sarcastic comments; on non-sarcastic rows L6 would only be
   told "not sarcastic". It therefore cannot change any hypothesis result. L1–L4 keep the eval set chosen by rule 6.
   The budget (LLM_MAIN_BUDGET_USD) was set after the pilot; rule 6 then decides full vs option B mechanically.
