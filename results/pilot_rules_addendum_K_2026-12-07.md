# Addendum K — enlarged test subset C2 and prompt ablation (B, C)
Written 2026-12-07, after the C1 analysis (2026-11-27) and BEFORE any LLM call on the prompt variants and before C2 is
drawn. Complements PREREGISTRATION.md, pilot_rules.md, addenda A–I and J, which are not changed. FROZEN.json is not
edited. Prompted by supervisor review of the C1 results (2026-12-07). Everything in this addendum is decided before the
data it concerns are produced; the C1 results are known, and this is stated wherever it matters.

## K1. Reasons
1. C1 (318 comments; 16 sarcastic Neutral, 6 sarcastic Positive) leaves H1, H4, H5 and the error-direction cells
   inconclusive. A larger subset that over-samples the sarcastic Neutral and Positive cells is drawn (C2, K3).
2. The frozen system prompt states that the intended sentiment of a sarcastic comment is "typically the inverse" of the
   literal sentiment, and the intent agent says "sarcastic praise is usually negative". C1 showed a strong Negative bias on
   sarcastic comments. Two prompt variants test whether this wording drives the bias (K2). This ablation is added after
   the C1 results were seen; it is reported as a pre-specified, post-C1 analysis, not as part of the original design.

## K2. Prompt variants (built by scripts/make_ablation_prompts.py; versions in results/ablation_prompts.json)
- A = the frozen prompts (prompts/, version 35374b1317dc). Not changed.
- B = guideline-aligned: the fixed inversion rule is removed from the system rules, the agent rules and the intent agent.
  The model judges the intended sentiment from what the writer means in context, following thesis §3.4.1 ("the polarity
  reflecting the speaker's actual intended meaning once sarcasm was accounted for"). The neutral-stays-neutral rule is
  also removed (it is not in the annotation guideline).
- C = B's principle plus explicit reasoning: for a sarcastic comment, identify the target of the remark, judge the
  writer's stance toward it (against / neutral / in favour), and give the intended sentiment as the polarity of that
  stance. "target" and "stance" are added to the intent-agent and final JSON (parsing ignores extra keys).
- Everything else is identical to A: model, endpoint, generation, retrieval (view, k = 8, per-post limit, train-only
  index), retrieved examples, agent structure, detector note, input truncation. The frozen prompts/ folder is not written.
- No wording of B or C is changed after the first B or C call, except to fix a format or parse failure (pilot rule 3);
  any such fix is logged and the pilot is repeated.

## K3. Conditions
- L4B, L4C: L4 (multi-agent, retrieved examples) with prompt variant B or C, on the gold-sarcastic comments of the set.
- HY1B, HY1C: HY1 (exp7 detector, seeds 42–44, routes predicted-sarcastic comments to the L4 resolver with the detector
  note) with prompt variant B or C, on the routed comments of the set; non-routed comments keep exp7's label.
- A is the existing L4 and HY1 runs. L4B/L4C are not run on non-sarcastic comments (cost); the non-sarcastic effect of
  B and C is measured through HY1B/HY1C, whose routed set includes the detector's false positives.

## K4. Pilot of B and C (validation; decision support only)
- Comments: the 300 pilot validation comments (data/eval_sets/pilot_val_300.txt): L4B/L4C on its gold-sarcastic
  comments, HY1B/HY1C on the comments routed by each exp7 seed (validation predictions). Run set name 'pilotab'.
- Gate (as pilot rule 2): every condition parses ≥ 95% of its items; leakage test passes (no target gold label in any
  prompt; no oracle note; detector note in every hybrid call; no rule-A wording); served model = registered model.
- The pilot measures the cost per item (u_L4B, u_L4C, u_HY1B, u_HY1C) for K5. **No pilot scores are computed**, and both
  B and C go to the test set whatever the pilot shows (no selection between variants).
- Output: results/ablation_pilot.json (written once by notebook 11b).

## K5. Test subset C2 (drawn by notebooks/10d_eval_subset_C2.ipynb after the pilot)
- Population, strata and order as in J3: 6,875 test comments; 18 strata "is_sarcastic|sentiment|script_type"; strata in
  sorted order, ids in file order permuted once with numpy.random.default_rng(42). This reproduces C1 exactly as the first
  a_s ids of each stratum (checked).
- Targets: sarcastic Positive: all comments (118); sarcastic Neutral: 120; sarcastic Negative: 162; non-sarcastic: 600.
  Each sarcastic target is split over its three script strata, and the non-sarcastic target over its nine strata, in
  proportion to stratum size (largest remainder; ties by stratum key). Each stratum takes max(its allocation, its C1
  count) ids from the front of its permutation, so C1 ⊂ C2 (C2 ≈ 1,000 comments).
- Cost: 1.10 × [ existing conditions on C2 \ C1 by the J3 formula + |sarcastic(C2)| × (u_L4B + u_L4C)
  + |routed(C2)| × (u_HY1B + u_HY1C) ], routed = flagged by at least one exp7 seed. Budget = DeepInfra balance after the
  pilot − $0.20. If the cost exceeds the budget, the sarcastic-Negative and non-sarcastic targets are multiplied by the
  same factor f (steps of 0.01) until it fits; the sarcastic Positive and Neutral targets are never reduced. If f < 0.50
  the draw stops and the shortfall is reported instead.
- Output: data/eval_sets/test_C2.txt and results/eval_set_C2.json (ids hash, f, counts, projection), written once.

## K6. Runs
- Existing frozen conditions (HY1, L4, L6, HY3, L3, L2, L1, A1): notebook 11 with EVAL = "C2", same run folders (set
  'main'); the C1 comments are already answered and are not called again. Outputs: results/test_outputs_C2/,
  results/test_runs_manifest_C2.json.
- Ablation: notebook 11b, MODE = "test", order L4B → L4C → HY1B → HY1C. Outputs: results/test_outputs_C2/hy1{b,c}_s*.csv,
  results/ablation_runs_manifest_C2.json.
- Each condition is run once on C2; API failures are re-run for the failed items only; unparsed answers count as wrong.

## K7. Analysis (fixed now; run once on C2)
1. H1–H5 with the registered rules, statistics and verdict rule (paired post-level cluster bootstrap over the posts of C2,
   10,000 resamples, seed 42; one-sided p; Holm across H1–H5 within each seed at α = 0.025; McNemar as support). C2 is
   reported as the main test of H1–H5; C1 stays reported as the first stage and is not re-analysed or replaced.
2. Prompt ablation, on the gold-sarcastic comments of C2 (paired, same comments, same bootstrap):
   - Primary: sentiment Macro-F1 of L4B − L4 and L4C − L4. "Better" if the 95% CI lower bound > 0 and the Holm-adjusted
     one-sided p ≤ 0.025 (Holm across the two contrasts).
   - Secondary: Negative over-prediction on sarcastic Neutral + Positive (pooled, and each cell): B − A and C − A, CI.
   - Hybrids, per seed: HY1B and HY1C vs HY1 and vs exp7 on overall, sarcastic and non-sarcastic Macro-F1 (CI;
     descriptive).
   - Interpretation fixed now: if B or C is better on the primary contrast, the paper reports the inversion wording as a
     correctable cause of the bias; if neither is, the negative conclusion is reported as robust to these two prompt
     changes (not to prompts in general).
3. Error categories with exact counts and 95% Wilson intervals, for every system: sarcastic Neutral → Negative, sarcastic
   Positive → Negative, sarcastic Negative → Positive (ironic praise read literally), and non-sarcastic comments whose
   label a hybrid changed (correct → wrong, wrong → correct).
4. Script strata and the descriptive analyses of notebook 12 are repeated on C2 as before.

## K8. Reporting
- C2, its sampling rule and the ablation are reported as a post-C1 extension (deviation D35) in the paper's deviation table,
  with this addendum's date and commit.
- All intervals and counts are reported, including those that favour the original prompt.
