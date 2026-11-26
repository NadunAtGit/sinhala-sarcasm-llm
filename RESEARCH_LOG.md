# Research log — Detect, Then Reason
Entries before 2026-11-26 were compiled on 2026-11-26 from notebook log cells and the development chat; entries marked (chat) were checked by the author.


### 2026-11-26 · [DECISION] Verdict rule for H1–H5 (before any test-set LLM run)
- A hypothesis is "supported" for a seed only if BOTH hold: (a) its CI rule in PREREGISTRATION.md §2, and (b) its Holm-adjusted one-sided p ≤ 0.025 (Holm across H1–H5 within the seed, §3).
- Reason: PREREGISTRATION §3 states both but not how they combine; requiring both is the stricter reading. Implemented in notebook 12 (unchanged); no test data seen.

- configs/base.yaml frozen: true (commit <paste the hash from `git log -1 --format=%h`>).

3e6e7c2