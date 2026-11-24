# Memorisation probe — decision rules (stated before the probe runs)
Written: 2026-11-24T23:35 · model meta-llama/Llama-3.3-70B-Instruct-Turbo · notebook 10b_memorisation_probe.ipynb

Units: 200 test comments (≥ 10 words, stratified by script, seed 42) and all test-post captions with ≥ 10 words.
Split: first ceil(n/2) whitespace words = prompt; the rest = reference. Temperature 0, no JSON mode.
Similarity: difflib ratio between the reference and the completion cut to the reference's length (characters,
whitespace-normalised, case-folded). Near-verbatim = similarity ≥ 0.80.

R1 (verbatim recall): near-verbatim rate under the guided instruction, per unit type.
R2 (guided > general): one-sided Wilcoxon signed-rank test on paired similarities, per unit type, p < 0.05.
Verdict per unit type:
- "no evidence of memorisation": near-verbatim rate ≤ 1% and R2 not significant;
- "possible memorisation": otherwise. Then the flagged ids are listed, reported as a threat to validity, and the main
  test analysis is repeated without the affected comments/posts as a sensitivity analysis (descriptive only).
The frozen design is not changed by this probe in either case.
