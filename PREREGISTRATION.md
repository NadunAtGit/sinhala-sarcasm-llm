# Pre-registration — Detect, Then Reason (hybrid encoder–LLM)
Frozen 2026-11-24T22:55 at commit `66dd354214256c9bf3fa488fc40af2c7a41e84bd`, tag `v1.0-frozen`. Machine-readable copy: `FROZEN.json`.
Rules: `results/pilot_rules.md` (2026-11-23, before the pilot) and `results/pilot_rules_addendum_2026-11-24.md` (points A–H before the pilot; point I after the pilot, on cost grounds only, before this freeze).

## 1. Fixed design
- LLM: `meta-llama/Llama-3.3-70B-Instruct-Turbo` via https://api.deepinfra.com/v1/openai (FP8 "Turbo" serving), generation {"temperature": 0.0, "max_tokens": 2048, "json_mode": true}.
- Prompt versions: base `35374b1317dc`, multi-agent `38a8806d7143`, hybrid `41ae8564a50a` (validated on the dev-20 runs).
- Input: XLM-R-equivalent view of each comment and caption (`text_enc`, `context_enc`; 256 tokens, only_second truncation).
- Retrieval: bge-m3 (5617a9f61b028005a4858fdac845db406aefb181), view `comment`, k = 8, at most 2 examples per training post, training split only.
- Few-shot (L2): P545C40, P358C57, P742C43, P39C71, P532C23, P755C12.
- Detector for the hybrids: exp7 XLM-R-large multi-task, seeds 42, 43, 44 (thesis prediction files, hashes in FROZEN.json).
- Conditions on test: HY1 and HY3 (each detector seed, full test set, 6,875); L6 on the 2,277 gold-sarcastic rows (addendum I); L4, L3, L2, L1 on the **full test set (6,875)**;
  HYo computed offline (gold routing + L6).
- A1 = L4 with the caption removed from the target and from every retrieved example, on the 2,277 gold-sarcastic rows (fixed before the pilot).
- Dropped before the pilot: HY2 (detector files contain no probabilities); L5 (no glossary built).
- Encoder oracle E2 (exp9, XLM-R-large hierarchical with gold sarcasm to the sentiment head): seeds [42, 43, 44].

## 2. Hypotheses and decision rules
All differences are paired (same comments, same encoder seed). "CI" = paired post-level cluster-bootstrap 95% percentile interval.

| H | Comparison | Metric | Supported if |
|---|---|---|---|
| H1 | HY1 vs exp6 sentiment-only large (same seed) | Sentiment Macro-F1 on gold-sarcastic comments | CI lower bound of (HY1 − exp6) > 0 |
| H2 | HY1 vs exp7 multi-task large (same seed) | Sarcasm penalty; non-sarcastic Macro-F1 | CI upper bound of Δ penalty < 0 **and** CI lower bound of Δ non-sarcastic Macro-F1 > −0.01 (non-inferiority) |
| H3 | L4 vs exp7 multi-task large (each seed) | Sarcasm-detection Macro-F1 | CI upper bound of (L4 − exp7) < +0.01 (the LLM does not detect better than the encoder) |
| H4 | (L6 − L4) vs (E2 − E3), E3 = exp8 hierarchical (same seed) | Gain in sentiment Macro-F1 on the 2,277 gold-sarcastic rows | CI lower bound of (L6 − L4) − (E2 − E3) > 0. Secondary: (E2 − E1), E1 = exp6 |
| H5 | HY1 vs exp7 (same seed) | Negative over-prediction on gold-sarcastic Neutral + Positive, pooled (n = 462) | CI upper bound of (HY1 − exp7) < 0; Neutral (n = 344) and Positive (n = 118) cells reported separately |

Each hypothesis is decided per detector/encoder seed (42, 43, 44); all three outcomes are reported.

## 3. Statistics
- Paired post-level cluster bootstrap, 10,000 resamples of the 99 test posts, seed 42; percentile 95% CI.
- p-values for Holm: one-sided bootstrap p in the hypothesised direction (share of resamples on the wrong side of the
  decision bound: 0, −0.01 or +0.01); H2 uses the larger of its two p-values. Holm across H1–H5 within each seed at α = 0.025.
- McNemar (continuity-corrected) on sentiment correctness, on the subset each hypothesis concerns (supporting).
- When L1–L4/L6 use option B, every comparison with them restricts the encoder to the same ids.
- Baselines reproduced by `stats.py` within ±0.0005 of the ICARC three-seed means: exp6 0.6461 / sarcastic 0.4544;
  exp7 0.6501 / 0.4502 / detection 0.7547; exp8 0.6483 / 0.4487 / detection 0.7473.

## 4. Procedure
- Each condition is scored on test **once**. API failures are re-run for the failed items only; unparsed answers count as wrong.
- No prompt, k, routing or label-mapping change after this freeze. Any change is logged in RESEARCH_LOG.md as a deviation with its reason.
- Run order: HY1 → L4 → L6/HYo → HY3 → L3 → L2 → L1 → A1.
- Rationale grounding (descriptive): evidence_rate (answers citing ≥ 1 shown example) and evidence_valid (among citing
  answers, all cited ids were shown); read as "cites only shown examples", not as causal use.
- Secondary (descriptive only): ladder L1→L4, HY1 vs HY3, routing recall, HY1 vs HYo, script strata, synthesis vs
  intent agent, false-positive flips of the hybrids, error analysis with native-speaker review of 100 rationales.

## 5. Pilot summary (validation, 300 comments; decision support only)
- k rule: L4 sarcastic-subset Macro-F1 k4 0.261 vs k8 0.335 → k = 8.
- Parse rates: L1 100%, L2 100%, L3_k4 100%, L3_k8 100%, L4_k4 100%, L4_k8 100%, L6_k8 100%, HY1 s42 100%, HY1 s43 100%, HY1 s44 100%, HY3 s42 100%, HY3 s43 100%, HY3 s44 100%.
- Non-determinism: L4 100.0% same answer (n = 30, fresh vs cached); L3 98.0% (n = 50, two fresh calls).
- Pilot spend $2.58; projected test spend $41.44 (budget $42.00).
