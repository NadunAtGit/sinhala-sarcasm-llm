# Pilot decision rules (stated before the pilot runs)
Written: 2026-11-23T20:01 · pilot set data/eval_sets/pilot_val_300.txt · model meta-llama/Llama-3.3-70B-Instruct-Turbo

1. k (retrieval, all retrieval conditions L3, L4, L6, HY1, HY3, A1): the k in {4, 8} with the higher
   sarcastic-subset sentiment Macro-F1 of **L4** on the pilot, rounded to 3 decimals; ties go to k = 4 (cheaper).
   L3 at both k is reported but does not decide.
2. Go / no-go: every LLM condition parses >= 95% of its pilot items (hybrids: of routed items); every retrieved
   example comes from a training post; only the registered model is served. Non-determinism agreement is reported.
3. Prompt changes after the pilot: only for format/parse failures, never to raise scores; any change means a new
   prompt version and a re-run of the pilot under a new set name.
4. HY2 (confidence bands): dropped — the exp7 prediction files contain labels only, no probabilities.
5. L5 (glossary): not kept — no glossary collection was built before the pilot.
6. Eval set for the LLM-alone conditions (L1–L4, L6): the full test set (6,875) if the projected cost of all main runs
   fits the test-run budget (LLM_MAIN_BUDGET_USD in .env); otherwise option B (all 2,277 sarcastic + 2,277
   non-sarcastic sampled by script, seed 2026). Hybrids always run on the full test set.
7. H2 non-inferiority margin on non-sarcastic Macro-F1: -0.01 (fixed now).
