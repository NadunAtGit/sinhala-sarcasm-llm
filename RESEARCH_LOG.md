# Research log — Detect, Then Reason
Entries up to 2026-11-25 were compiled on 2026-11-26 from notebook log cells and the development chat, and completed on 2026-11-27 from the repository history. Entries marked (notebook) are copied from notebook outputs; entries marked (chat) are reconstructed from the development chat and must be checked by the author. Results in this log are for Chapters 4–5 only.


### 2026-11-21 · Data preparation (notebook 01) (notebook; commit 8aec185)
- Source: train_v2.0.parquet, val_v2.0.parquet, test_v2.0.parquet + *_ids.csv (ID sets match exactly).
- §5.1 counts: all pass. Test posts: 99; test post_groups: 97. Validation: 101 posts, 98 post_groups.
- Context column given to the LLM: `context` (same text the encoder saw). Script type from the thesis parquet (`script_type`): latin, mixed, sinhala.
- Encoder sentiment ids: {'0': 'negative', '1': 'neutral', '2': 'positive'}.
- Eval sets (seed 42): test_full 6875, option B 4554, pilot 300 {(1, negative): 80, (1, neutral): 60, (1, positive): 40, (0, negative): 40, (0, neutral): 40, (0, positive): 40}; dev_val_20.
- Env: Python 3.13.15, pandas 3.1.1, numpy 2.5.5, Windows.

### 2026-11-21 · Shared scorer; encoder baselines reproduced (notebook 02) (notebook; commit 209a8b2)
- 42 prediction files (7 models, seeds 42–44, val + test), all aligned with gold; labels only, no probabilities (→ HY2 dropped, D05).
- Reproduction vs ICARC-MS: PASS (max |diff| 0.0000).
- Bootstrap: 10,000 resamples, seed 42; post_group instead of post changes CI width by +1.8% (post kept).

### 2026-11-21 · LLM client verified on Groq (notebook 03) (notebook; commit eab113e)
- openai/gpt-oss-120b returned as requested; JSON mode works; parse 5/5; cache re-run 100% hits.
- Projection (option B, assumed templates) ≈ $66 at list price; free tier infeasible.

### 2026-11-21 · Encoder-equivalent LLM input (notebook 01b) (notebook; commit 40a172e)
- Every comment–caption pair shown to the LLM is truncated as the encoder saw it (MAX_LEN 256, only_second, comment cap 248).
- Coverage vs thesis Table 4.2: pair 82.45% (thesis 82.50), comment-cut 0.55% (0.53); identical to tokenizer only_second truncation on 99.7% of 2,000 rows.
- Approximation: public tokenizer lacks the thesis's 213 added emoji tokens (±1–2 tokens on affected rows) (D30).

### 2026-11-21 · Prompts v1, L1, L2 (notebook 04) (commit ba28655)
- Research prompts (thesis §3.4 rules), fixed few-shot set drawn by rule, runner with test guard; L1/L2 on dev-20 (gpt-oss, later archived).

### 2026-11-22 · Retrieval embeddings and L3 (notebooks 05, 06) (notebook; commits 9b05ae8, 373b4ee)
- bge-m3 embeddings for train/val/test, comment and comment_caption views (Colab, Tesla T4).
- Val sarcasm-label agreement @8: comment 0.6647 vs comment_caption 0.6108 (chance 0.5616) → view = comment (pre-stated rule).
- Sarcastic queries, share of sarcastic neighbours (train base rate 0.3228): Sinhala 0.5657, mixed 0.5400, Latin 0.4748, all 0.5432.
- Fix: _select widens its candidate pool when the 2-per-post cap exhausts it. L3 dev-20 (k = 8): parse 100%, leakage PASS.

### 2026-11-22 · H4 encoder comparison proposed (chat)
- E2 − E3 (exp9 − exp8, architecture-matched) proposed as the H4 encoder comparison, before E2 was trained. Not logged at the time.

### 2026-11-22/23 · Provider and model decision (chat; dates to confirm)
- Groq free-tier daily limit reached during multi-agent development; paid Developer tier unavailable → DeepInfra (OpenAI-compatible) (D01, D26).
- Model fixed as meta-llama/Llama-3.3-70B-Instruct-Turbo on non-outcome grounds (the proposal's model); "Turbo" = FP8 serving (limitation).
- reasoning_effort removed from configs/base.yaml; dev sets re-run under new names.

### 2026-11-23 · E2 oracle trained (Kaggle) (chat)
- exp9 = exp8 architecture with the gold sarcasm label embedded (sarc_dim 64); lr 5e-6, batch 32, ≤ 10 epochs, patience 3; gradient checkpointing; per-epoch resume; Tesla T4.
- Seeds 42 and 43 completed 2026-11-23 (10 and 9 epochs); seed 44 on 2026-11-24 (10 epochs). Weights deleted after prediction (D16).

### 2026-11-23 · Pilot rules written (results/pilot_rules.md, 20:01)

### 2026-11-23 · E2 − E1 computed, first version (notebook 09) (chat; commit 424ed3e)
- E2 vs exp6 on test for seeds 42/43, bootstrap seed = model seed. Superseded on 2026-11-24. Scorer reproduction gate and analysis module added.

### 2026-11-24 11:03 · H4 primary changed to E2 − E3 (commit 208d588) (D10)
- Adopted before the pilot and before any LLM test run: PRIMARY = E2 − E3; E2 − E1 secondary. Both reported in full.

### 2026-11-24 · E2 oracle, all three seeds (notebook 09 re-run) (notebook) [Ch5 only]
- Reproduction gate PASS (12/12). E2 − E3 Δ sarcastic-subset Macro-F1 +0.0052 ± 0.0063 (0/3 seeds CI above 0); E2 − E1 −0.0004 ± 0.0191 (full test set).

### 2026-11-24 · Run audit and reset (notebook 06) (notebook)
- Dev runs from gpt-oss-120b (Groq, 21–22 Nov) and Llama-3.3-70B-Instruct-Turbo (DeepInfra, 23–24 Nov) archived to runs_archive_2026-11-24/; none used for any design decision.

### 2026-11-24 · evidence_ids parsing fix and citation instruction (notebook 06) (notebook)
- "[]" read as a cited id → schemas.coerce_ids (D15); 60/60 single-pass dev answers cited nothing → citation required when examples are shown (addendum G, H).
- First version copied the example id P47C30 into 9/20 L1 answers → example id removed. Final base version 35374b1317dc.

### 2026-11-24 · Multi-agent L4/L6 rebuilt (notebook 07) (notebook; earlier implementation kept in 66dd354)
- Multi-agent version 38a8806d7143; leakage PASS; L4/L6 dev-20 parse 100%; L6 oracle compliance 100%.
- SPLIT made a variable; A1 added (caption removed from target and examples), dev parse 100% on 11 gold-sarcastic comments.

### 2026-11-24 · Hybrid pipeline (notebook 08) (notebook)
- Detector exp7 seeds 42–44, labels only. Routing share on validation 0.352. hybrid_note added; hybrid version 41ae8564a50a.
- Leakage, passthrough, completeness, train-only retrieval and served-model checks PASS; HY1 dev-20 parse 100%.

### 2026-11-24 · reasoning_effort clarification (chat)
- LLMClient.chat defaults to reasoning_effort="low"; single-pass conditions (L1–L3, HY3) send it, multi-agent calls do not (D02). Identical in pilot and test.

### 2026-11-24 · Pilot and Gate G1 freeze (notebook 10) (notebook; commit a244ffd, 23:26) [numbers: Ch4 only]
- Pilot on 300 validation comments (89 posts); rules written first. Routing s42/s43/s44: 151/167/162, recall 0.694/0.767/0.750, precision 0.828/0.826/0.833.
- Rule 1: L4 sarcastic Macro-F1 k4 0.261 vs k8 0.335 → k = 8. Gate GO (all parse 100%, no length cut, train-only retrieval, model_ok).
- Non-determinism L4 100% (n = 30), L3 98% (n = 50). Spend $2.582. Projection: full $41.44, option B $33.66; budget $42 → full test set.
- HY2 dropped, L5 not kept. FROZEN.json and PREREGISTRATION.md written (2026-11-24T22:55).
- Correction (D32): the notebook's log line says the pilot file used "seed 2026"; the file was created in notebook 01 with seed 42.
- Note (D21): after a PC shutdown the pilot notebook was re-run from saved answers; non-determinism values are from the first execution.
- Note: addendum point I (L6 on gold-sarcastic rows) and the budget figure were set after the pilot results were seen, on cost grounds.
- Correction (2026-11-27): the tag v1.0-frozen was not created at the freeze; it was created on a244ffd on 2026-11-26 (see below).

### 2026-11-25 · Memorisation probe (notebook 10b, after the freeze) (commit 25b815a)
- Rules in results/memorisation_rules.md (written 2026-11-24T23:35). Units: 200 test comments, 79 test-post captions; temperature 0; spend $0.048.
- Comment: mean similarity general 0.250, guided 0.255, floor 0.188; near-verbatim guided 0.5%; Wilcoxon p = 0.300 → no evidence of memorisation.
- Caption: general 0.214, guided 0.215, floor 0.177; near-verbatim 0.0%; p = 0.605 → no evidence of memorisation.

### 2026-11-25 · Test-run notebook, dry run (notebook 11) (commit 954fb7f)
- All frozen-design checks PASS; split val; run set 'dryrun'; k = 8; spend $0.00. L1–L4 300/300, L6 180/180, A1 11/11, HY1/HY3 151/167/162; parse 100%.

### 2026-11-25 · Analysis and error-analysis notebooks (12, 13), dry runs on the pilot (commit 9233f7c)
- Notebook 12: H1–H5 engine. Notebook 13: review-sheet sampling rule (70 sarcastic 35/35 + 30 non-sarcastic 15/15, blind), written before the sample is drawn.

### 2026-11-26 · Housekeeping before the test runs
- Tag v1.0-frozen created on a244ffd (freeze commit) at 22:31; it did not exist before. FROZEN.json records 66dd354, the commit before the freeze files.
- LLM caches (data/cache/, cache/multi_agent_cache.sqlite) removed from git tracking (7f8b92c); copies remain in earlier commits (repository private).
- Notebook 11 dry run after housekeeping: all checks PASS, $0.00, all conditions complete, parse 100%. (chat)

### 2026-11-26 · [DECISION] Verdict rule for H1–H5 (before any test-set LLM run) (commit 3ee7bc1)
- A hypothesis is "supported" for a seed only if BOTH hold: (a) its CI rule in PREREGISTRATION.md §2, and (b) its Holm-adjusted one-sided p ≤ 0.025 (Holm across H1–H5 within the seed, §3).
- Reason: PREREGISTRATION §3 states both but not how they combine; requiring both is the stricter reading. Implemented in notebook 12 (unchanged); no test data seen.

### 2026-11-26 · configs/base.yaml frozen: true (commit 3e6e7c2) (D22)
- The only configuration change since the freeze (plus a trailing newline); prompts, src and data/processed unchanged since a244ffd.

### 2026-11-26 · [DEVIATION D34] Cost-limited test subset C1 (addendum J) (chat; commit 8de4ce0, 2026-11-27 00:01)
- Only ~$2 of API credit available; the full test run ($41.44 projected) cannot be funded within the thesis timeline.
- Addendum J written and committed before any test call; notebooks 10c–13 gained EVAL = "C1".
- Unsupported hypotheses are reported as "not supported — inconclusive at this sample size".

### 2026-11-27 · Test subset C1 drawn (notebook 10c, addendum J) (commit 8d43b27, 00:03)
- Full-test projection reproduced ($41.44; 2,999 comments routed by at least one exp7 seed).
- Balance $2.13 − $0.20 → budget $1.93; n = 318 test comments (88 posts; 106 gold-sarcastic; 142 routed); projected $1.9287.
- Stratified sarcasm × sentiment × script, seed 42; ids in data/eval_sets/test_C1.txt (sha256 5423c70a2972c5fa); no test call made before drawing.

### 2026-11-27 · Test runs (notebook 11, mode test, eval C1) (commit 9bac733, 01:47)
- All frozen-design checks PASS (incl. base.yaml frozen, addendum J hash, C1 id-file hash); split test; run set 'main'; k = 8; run followed commit 8d43b27 (manifest git_commit field empty).
- One session ~00:10–01:44; spend $1.651 (cap $1.93); 0 errors; served model as registered for every call.
- Completeness: L1–L4 318/318, L6 106/106, A1 106/106, HY1/HY3 s42 115, s43 121, s44 118; parse 100% everywhere.
- DeepInfra sent an 80% usage e-mail during L4 (account alert; no effect on the run). (chat)

### 2026-11-27 · Analysis (notebook 12, mode test, eval C1) — run once (commit ee8701d, 01:51)
- 10,000 paired post-level resamples (seed 42); Holm per seed at α = 0.025; rows 318 (106 gold-sarcastic); outputs results/analysis_C1 (ANALYSED.json 01:49).
- H1 not supported (all seeds); H2 not supported (all seeds); H3 SUPPORTED s42, not supported s43, s44 (CI rule met, Holm p 0.051 / 0.070); H4 not supported (all seeds; CI rule met s44, Holm p 0.0515); H5 not supported s42, s43, opposite direction s44.

### 2026-11-27 · Error analysis (notebook 13, mode test, eval C1) — descriptive
- Outputs results/error_analysis_C1 (1_–6_ CSVs, review_sheet.csv/.xlsx, review_key.csv); review sampling rule written first (results/review_sampling_rule_C1.md, 01:53).
- Review sheet: 96 L4 rationales (only 31 wrong gold-sarcastic answers existed, so 66 + 30), blind; key file separate.

### 2026-11-27 · Review sheet prepared; summary notebook added
- review_sheet.xlsx: dropdowns restricted to the rubric values, frozen header, column widths; content columns unchanged (asserted); original kept as review_sheet_original_backup.xlsx. review_key.csv not opened.
- notebooks/13b_review_summary.ipynb: validates every rubric cell, then joins the key and writes review_summary.csv (Table 6.2). Tested on a randomly filled copy outside the repository (fixed: "NA" read as missing).

### 2026-11-27 · Personal-data check (results/pii_review_list.csv)
- Search of the encoder view sent to the provider (text_enc, context_enc; all splits) for @-mentions and phone-like number patterns: 214 distinct matches (55 mentions, 159 number patterns); none in the 318 C1 comments.
- Checked by the author: number patterns are business contact numbers; @-mentions are generic tags (e.g. @highlights, @followers) or public pages, including politicians'. None identifies a private individual; no masking (all rows "No" / "keep").

### 2026-11-27 · Release plan
- The development repository stays private (its history contains the LLM caches). Prompts, configurations, code and predictions will be released in a new public repository without the development history. Corpus release terms: [TO CONFIRM]. Rationale fields in predictions quote comment text: [TO DECIDE whether to strip them].

## 2026-12-08 · Test runs (notebook 11, mode test)
- Frozen design 2026-11-24T22:55; all frozen-design checks PASS; eval C2 (1,000 comments); split test; run set 'main'; k = 8.
- Conditions this session: HY1, L4, L6, HY3, L3, L2, L1, A1; session spend $3.93 (cap $6.00).
- Completeness: L1 1000/1000, L2 1000/1000, L3 1000/1000, L4 1000/1000, L6 400/400, A1 400/400, HY1 s42 388/388, HY1 s43 415/415, HY1 s44 395/395, HY3 s42 388/388, HY3 s43 415/415, HY3 s44 395/395.
- Parse: L1 100.0%, L2 100.0%, L3 100.0%, L4 100.0%, L6 100.0%, A1 100.0%, HY1 s42 100.0%, HY1 s43 100.0%, HY1 s44 100.0%, HY3 s42 100.0%, HY3 s43 100.0%, HY3 s44 100.0%.
- No scores computed in this notebook.