# Addendum J — cost-limited test evaluation set (C1)
Written 2026-11-26, after the freeze (2026-11-24T22:55) and BEFORE any test-set LLM call (no `runs/*_test_*` folder
exists; no test prediction of any LLM condition has been produced or seen). Complements PREREGISTRATION.md, pilot_rules.md
and addendum A–I, which are not changed. FROZEN.json is not edited; this file and `results/eval_set_C1.json` record the change.

## J1. Reason
The full test run (pilot projection $41.44, PREREGISTRATION §5) cannot be funded within the thesis timeline; about $2 of API
credit is available. The test evaluation is therefore run on a random, stratified subset whose size is set by that budget.
The reason is external to the data; the size follows mechanically from the budget (J3).

## J2. What changes
- Every LLM condition (HY1, HY3, L1, L2, L3, L4, L6, A1) runs on the C1 subset (`data/eval_sets/test_C1.txt`) instead of the
  full test set (L1–L4, HY1, HY3) or the 2,277 gold-sarcastic rows (L6, A1). L6 and A1 run on the gold-sarcastic rows of C1;
  HY1 and HY3 on the C1 comments routed by each detector seed. HYo is computed from L6 as registered.
- Every encoder (exp6, exp7, exp8, exp9 = E2) is scored on exactly the same C1 ids (as PREREGISTRATION §3 already requires
  for option B).
- Nothing else changes: model, endpoint, generation, prompt versions, retrieval (view, k = 8, per-post limit, train-only
  index), few-shot ids, detector seeds, conditions, run order, hypotheses H1–H5 and their decision rules, the H2 margin,
  statistics (paired post-level cluster bootstrap over the posts present in C1, 10,000 resamples, seed 42; one-sided p;
  Holm across H1–H5 within each seed at α = 0.025; McNemar as support), the verdict rule (RESEARCH_LOG 2026-11-26), and the
  descriptive analyses.

## J3. Sampling rule (applied by notebooks/10c_eval_subset_C1.ipynb)
- Population: the 6,875 test comments in `data/processed/test.jsonl`.
- Strata: gold sarcasm (0/1) × gold intended sentiment (negative/neutral/positive) × script (sinhala/latin/mixed) = 18
  strata, keyed "is_sarcastic|sentiment|script_type".
- Order: strata sorted by key; within each stratum, the ids in file order are permuted once with
  `numpy.random.default_rng(42)` (one generator, strata in sorted order).
- Allocation for size n: proportional to stratum size, largest remainder (ties broken by stratum key); a stratum contributes
  the first a_s ids of its permutation (so smaller samples are nested in larger ones).
- Projected cost of a sample S: 1.10 × [ |routed(S)| × (u_HY1 + u_HY3) + |S| × (u_L4 + u_L3 + u_L2 + u_L1)
  + |sarcastic(S)| × (u_L6 + u_L4 for A1) ], where routed(S) = comments of S flagged by at least one exp7 seed (the cache
  shares repeats across seeds) and u_c = mean pilot cost per item of condition c (notebook 10, cell 25; recomputed from the
  pilot run folders at the prices in .env). With S = full test set this reproduces $41.44.
- Size: n = the largest n whose projected cost ≤ BUDGET_USD, where BUDGET_USD = DeepInfra balance at the time of drawing
  − $0.20. The balance, n, the projection, the stratum counts and the SHA-256 of the id file are written to
  `results/eval_set_C1.json`. The notebook refuses to overwrite an existing C1 file.

## J4. Running and reporting
- Notebook 11 runs C1 with run set 'main' (the same run folders a full run would use), session cap = BUDGET_USD.
  If the cap stops the run before C1 is complete, credit is added only to finish the same C1 set; the sample is not changed.
- Notebooks 12 and 13 analyse C1 once (outputs `results/analysis_C1/`, `results/error_analysis_C1/`; ANALYSED.json there).
- Power: C1 is about 5% of the full test set (≈ 100 of 2,277 gold-sarcastic comments, ≈ 20 of 462 Neutral + Positive);
  confidence intervals are roughly 4–5 times wider than on the full set. The verdicts keep the pre-registered rules. A hypothesis whose rule is not met is reported as
  "not supported — inconclusive at this sample size", never as evidence of no effect; all intervals are reported.
- The evaluation is reported as a cost-limited, pre-specified subset in Chapters 3–6 and in any paper (deviation D34).
- If the full test set is run later, its analysis is reported as the primary confirmatory analysis and C1 as the first
  stage; the C1 analysis is not repeated or replaced.
