# Search Strategy Report — Phases 1–2

## PRISMA 2020 Update Review: *Detect, Then Reason — A Hybrid Encoder–LLM Framework for Resolving Sarcasm-Induced Sentiment Errors in Sinhala and Singlish Social Media*

**Prepared:** 24 November 2026
**Status:** Phase 1 (existing-literature inventory and verification) ✅ complete · Phase 2 (search strategy and eligibility criteria) ✅ complete · Phase 3 (database retrieval) ⏸ **waiting for database exports** (see Section 9)
**Companion file:** `PRISMA_Screening_Workbook.xlsx` (all nine sheets + Read Me; PRISMA counts are live formulas)

> **Integrity statement.** No database search results, record counts, screening decisions or PRISMA numbers in this report or the workbook are estimated. The only retrieval counts reported are four OpenAlex pilot counts, which were actually returned on 24 Nov 2026 and are labelled as pilots. They are not part of the PRISMA identification total.

---

## 1. Research Scope

The review supports the research direction and the SLR Blueprint v3.0. It must provide evidence for four research questions:

| Study RQ | What the literature must establish |
|---|---|
| RQ1 — LLM alone vs fine-tuned XLM-R (detection and intended sentiment) | How prompted, retrieval-augmented and multi-agent LLMs compare with fine-tuned encoders on sarcasm and sentiment, especially in code-mixed and low-resource languages |
| RQ2 — Hybrid detector → LLM resolver | Whether encoder–LLM hybrids exist, how they route items to the LLM, and whether any is evaluated on sarcasm-induced sentiment errors |
| RQ3 — Which component helps (retrieval, decomposition, encoder signal, oracle) | Ablation evidence, and the contradiction between step-wise reasoning helping and sarcasm being holistic |
| RQ4 — Negative over-prediction; script effects | Evidence on intended (not perceived) sarcasm, polarity bias in sentiment predictions, and romanised/code-mixed text |

**Review design:** a PRISMA 2020 **update review**. The literature from the original Chapter 2 is the "previous studies" arm. The new search covers only what the extended study needs.

---

## 2. Phase 1 Result — Existing Literature Inventory and Verification

### 2.1 What was inventoried

| Group | Count |
|---|---|
| Entries in the F3 reference list | 47 |
| Cited in the text but **missing** from the reference list | 3 (Song et al., 2026; Tomás et al., 2022; Senevirathne et al., 2020) |
| Own prior work (thesis; three-seed ICARC paper) | 2 (cited as sources of findings; not counted in PRISMA) |
| **Total inventoried** | **52** |

Each item was checked against a publisher page, ACL Anthology, arXiv, Crossref, DBLP or OpenAlex record on 24 Nov 2026. The full table is on Sheet 8, *Existing vs New Literature*.

### 2.2 Verification outcome

| Status | Meaning | Count |
|---|---|---|
| V | Record found and matches the thesis citation | 30 |
| V* | Record found, but the thesis citation needs correcting | 13 |
| P | Exists, confirmed only through a secondary citation | 3 |
| U | Not found | 2 |
| G | Grey literature (non-scholarly) | 2 |
| Own work | Thesis and ICARC paper | 2 |
| **Total** | | **52** (two V items are the in-text-only Tomás and Senevirathne entries) |

**Provisional decisions:** **Retain 44 · Exclude 6 · Pending 2.** These are provisional. Under the v1.4 Deep Reading Requirement, retained papers that move to new SLR sections must be re-read at results level.

### 2.3 Citation errors that must be fixed in the thesis and the new paper

| As cited in F3 | Correct record | Problem |
|---|---|---|
| Herath et al., 2025 (Subasa) | **Haturusinghe**, Weerasooriya, Zampieri, Homan & Liyanage, NAACL 2025 SRW, pp. 260–270, doi:10.18653/v1/2025.naacl-srw.26 | Wrong first author |
| Wickramasinghe et al., 2025 (SinhalaMMLU) | **Pramodya** et al., EMNLP 2025, pp. 32943–32961, doi:10.18653/v1/2025.emnlp-main.1673 | Wrong first author |
| Timilsina & Joshi, 2021 | **Singh**, Timilsina, Bal & Joshi, ASONAM **2020**, pp. 301–308, doi:10.1109/ASONAM49781.2020.9381292 | Wrong authors and year |
| Senevirathna et al., 2025 | arXiv 2504.13545 lists **Rizvi** as first author; data are **banking customer reviews**, not social media | Author order; domain overstated |
| Hettiarachchi et al., 2024 (NSina) | Second author is **Premasiri**, not Premachandra | Author name |
| Apon et al., 2023 (BanglaSarc) | IEEE CSDE **2022**, doi:10.1109/CSDE56538.2022.10089322 | Year |
| Rani & Kumar, 2018 | AI Review 52(2):1415–1462, **2019** (online 2018) | Year |
| Kalaivani et al., 2025 | DravidianLangTech 2025, pp. 308–312 — uses **classical ML** (SGD, RF, DT, MNB) | Thesis says "incremental learning with RoBERTa" — not supported |
| De Mel & de Silva, 2025 (κ = 84.96%) | κ is reported in the separate **GeeSanBhava** paper, arXiv 2511.18146 | Wrong source for the statistic |
| Chakravarthi et al., 2025 | Single-author paper, SNAM 15(1):72 | "et al." in text |
| Sarcasm-R1 (Yang et al., 2025) | Findings of EMNLP 2025, doi:10.18653/v1/2025.findings-emnlp.570 | Venue missing |
| Freelon et al., 2024 | Annals of the AAPSS 715(1):16–37 | Garbled entry (excluded anyway) |
| Song et al., 2026 / Tomás et al., 2022 / Senevirathne et al., 2020 | See Sheet 8 | Missing from reference list |

**Needs your input:** the source behind "Song et al., 2026" (not located — a possible but unconfirmed match is Song & Zhang's 2025 survey, arXiv 2508.07959); Tasnim & Sultana (2023, ICCIT — not found); Chathuranga et al. (2019) — one later paper cites a *Chathuranga & Ranathunga, ICTer 2021* instead.

### 2.4 Existing papers provisionally excluded (and why)

| Paper | Code | Reason |
|---|---|---|
| Agarwal (2024); DataReportal (2024) | EX6 | Non-scholarly market/statistics reports — keep only in thesis Ch. 1 |
| Freelon et al. (2024) | EX1 | Data-access paper; the extended study collects no new data |
| Itani et al. (2017) | EX1 | Builds Arabic Facebook corpora; the translation-augmentation claim attributed to it is not shown in the abstract |
| Kalaivani et al. (2025) | EX1 | Political multiclass sentiment with classical ML; no sarcasm; the RoBERTa claim is unsupported |
| Tomás et al. (2023) | EX8 | Multimodal irony detection — outside text-only scope |

### 2.5 Candidate new papers found during verification

Forty candidate records were identified while verifying references (PRISMA "other methods"). They are on Sheet 2 as `OM-001`–`OM-040` with status **Pending**. **None has been screened or included yet.** They include candidates that bear directly on the gaps:

- **Hybrid / routing (G6):** SuperICL (Findings ACL 2024 — RoBERTa label + confidence placed in the LLM prompt); SuperContext (ICLR 2024); Data Shunt+; Gatekeeper; L2D-Clinical; two 2025 SLM–LLM collaboration surveys.
- **Intended vs perceived sarcasm (G2/G4):** Jang & Frassinelli, IWCS 2025.
- **Explicit contradiction for 2.3/2.4:** Basu Roy Chowdhury & Chaturvedi (2021) report commonsense knowledge did **not** beat the baseline, against Li et al. (2021).
- **Decomposition contradiction (RQ3):** a 2025 study reports chain-of-thought has limited impact on sentiment analysis (arXiv 2501.08641), alongside Yao et al. (AAAI 2025).
- **Sinhala/Singlish LLMs:** SinLlama; a 2026 benchmark of language models on Unicode vs Romanized Sinhala; a secondary citation to SinLlama fine-tuned for Romanised Sinhala–English code-mixed sentiment (Abeynayake et al. — not yet located).
- **Code-mixed LLM vs encoder:** Majumder & Sen (2026); Deroy & Maity (FIRE 2024); Chanda et al. (FIRE 2024, ChatGPT + XLM-R); Balaga et al. (EMNLP 2025).

---

## 3. Search Themes and Keyword Groups

| Theme | Purpose (blueprint section) | Core keyword groups |
|---|---|---|
| T1 Sinhala / Singlish sentiment & NLP | 2.8 | Sinhala, Sinhalese, Singlish, "Romanized/Romanised Sinhala" × sentiment, sarcas*, irony, "language model", LLM* |
| T2 Sarcasm-aware sentiment: detection vs resolution | 2.4 | sarcas*, irony × sentiment, polarity × multi-task, joint, intended, perceived, "sarcasm-aware", "error analysis" |
| T3 Multilingual encoders for sarcasm | 2.3, 2.7 | sarcas*, irony × XLM-R, XLM-RoBERTa, mBERT, MuRIL, IndicBERT |
| T4 Code-mixed / low-resource sarcasm & sentiment | 2.7 | sarcas*, irony × code-mixed, code-switched, low-resource, under-resourced, romanized, transliterat* |
| T5 LLMs for sarcasm / irony | 2.5.1, 2.5.3 | sarcas*, irony × "large language model*", LLM*, GPT*, ChatGPT, Llama*, instruction-tuned |
| T6 LLMs for implicit / intended sentiment & pragmatics | 2.5.4 | "implicit sentiment", "intended sentiment", "figurative language", pragmatic* × LLM terms × sentiment |
| T7 RAG, multi-agent and prompted reasoning | 2.5.2 | retrieval-augmented, RAG, multi-agent, chain-of-thought, in-context learning, few-shot prompting × sarcas*, irony, implicit sentiment |
| T8 LLM vs fine-tuned encoder comparisons | 2.5.1, 2.7.3 | LLM terms × BERT, RoBERTa, fine-tuned, PLM × compar*, benchmark*, "reality check" |
| T9 Hybrid encoder–LLM architectures & confidence routing | 2.6 | hybrid, cascade*, routing, "learning to defer", deferral, "small language model*", collaborat*, plug-in × LLM terms × sentiment/sarcasm/emotion/"text classification" × confidence, uncertainty, encoder |
| T10 Label / negativity bias & calibration | 2.4.3, 2.9 (G4) | sentiment × "label bias", "negativity bias", "polarity bias", over-predict*, calibration × sarcas*, LLM, transformer |

Themes are deliberately separate rather than one broad string, so that each SLR section has a traceable search behind it.

---

## 4. Exact Boolean Search Strings (generic form)

Database-specific versions of every string (94 rows: 10 themes × 9 sources + 4 pilots) are on **Sheet 1, *Search Strategy***.

| ID | Period | Generic Boolean string (title / abstract / keywords) |
|---|---|---|
| T1 | 2019–2026 | `(Sinhala OR Sinhalese OR Singlish OR "Romanized Sinhala" OR "Romanised Sinhala") AND (sentiment OR sarcas* OR irony OR "language model" OR LLM*)` |
| T2 | 2019–2026 | `(sarcas* OR irony OR ironic) AND (sentiment OR polarity) AND ("multi-task" OR multitask OR joint OR intended OR "sarcasm-aware" OR "error analysis" OR perceived)` |
| T3 | 2019–2026 | `(sarcas* OR irony) AND ("XLM-R" OR "XLM-RoBERTa" OR mBERT OR "multilingual BERT" OR MuRIL OR IndicBERT OR "multilingual transformer")` |
| T4 | 2019–2026 | `(sarcas* OR irony) AND ("code-mixed" OR "code-switched" OR "code-mixing" OR "low-resource" OR "under-resourced" OR romanized OR romanised OR transliterat*)` |
| T5 | 2023–2026 | `(sarcas* OR irony OR ironic) AND ("large language model*" OR LLM* OR GPT* OR ChatGPT OR Llama* OR "instruction-tuned")` |
| T6 | 2023–2026 | `("implicit sentiment" OR "intended sentiment" OR "figurative language" OR pragmatic*) AND ("large language model*" OR LLM*) AND (sentiment OR sarcas* OR irony)` |
| T7 | 2023–2026 | `("retrieval-augmented" OR RAG OR "multi-agent" OR "chain-of-thought" OR "in-context learning" OR "few-shot prompting") AND (sarcas* OR irony OR "implicit sentiment")` |
| T8 | 2023–2026 | `("large language model*" OR LLM*) AND (BERT OR RoBERTa OR "fine-tuned" OR "pre-trained language model*") AND (sarcas* OR sentiment) AND (compar* OR benchmark* OR "reality check") AND ("code-mixed" OR "low-resource" OR multilingual OR sarcas*)` |
| T9 | 2023–2026 | `(hybrid OR cascade* OR routing OR "learning to defer" OR deferral OR "small language model*" OR collaborat* OR "plug-in") AND ("large language model*" OR LLM*) AND (sentiment OR sarcas* OR emotion OR "text classification") AND (confidence OR uncertainty OR BERT OR RoBERTa OR encoder)` |
| T10 | 2019–2026 | `sentiment AND ("label bias" OR "negativity bias" OR "polarity bias" OR "over-predict*" OR miscalibrat* OR calibration) AND (sarcas* OR "large language model*" OR transformer*)` |

**NOT operators:** none used. No exclusion term was justified strongly enough to risk losing relevant records; exclusions are handled at screening.

**Syntax per database (Sheet 1 contains the full strings):**
- **Scopus:** `TITLE-ABS-KEY(<string>) AND PUBYEAR > <start−1> AND PUBYEAR < 2027`
- **Web of Science:** `TS=(<string>)`
- **IEEE Xplore:** Command Search, All Metadata, `<string>` (IEEE allows at most 5 wildcards; split the string if it is rejected)
- **ACM DL:** `[Abstract: <string>]`
- **ScienceDirect:** simplified string (max 8 Boolean connectors, no wildcards), field = Title, abstract, keywords
- **SpringerLink:** simplified string; no abstract-only field, so take the first 200 results by relevance
- **ACL Anthology:** no Boolean interface. I run the exact string locally over the official `anthology+abstracts.bib` (title + abstract), which makes it fully reproducible
- **Google Scholar:** via Publish or Perish, first 200 results per string (supplementary only)
- **arXiv cs.CL:** `abs:(<string>)`; preprints are flagged and the peer-reviewed version is preferred when one exists

---

## 5. Databases — Selection Rationale

| Database | Role | Why |
|---|---|---|
| Scopus | Core | Broadest controlled index of CS journals and proceedings; full Boolean on TITLE-ABS-KEY; clean CSV export with abstracts |
| Web of Science | Core (if your library subscribes) | Quality-filtered index; complements Scopus; tab-delimited full-record export |
| IEEE Xplore | Core | Most Sinhala NLP work appears in IEEE venues (MERCon, SCSE, ICTer, ICARC, ICAC) |
| ACM DL | Core | KDD, TALLIP and other ACM venues hold key low-resource sentiment papers |
| ACL Anthology | Core | The primary venue for sarcasm, LLM-reasoning and Sinhala NLP papers (ACL, EMNLP, NAACL, Findings, SemEval, workshops) |
| ScienceDirect | Core | Journal literature (e.g., Information Processing & Management, Data in Brief); used in the original review |
| SpringerLink | Supplementary | Used in the original review; weak field search |
| Google Scholar | Supplementary | Discovery and citation searching only — not reproducible enough to be primary |
| arXiv | Supplementary | 2025–2026 LLM and hybrid work appears there first |
| OpenAlex | Pilot only | Used for verification and four pilot counts. Not used for retrieval: OR-grouped queries were silently ignored, and the keyless service began returning errors after about 15 calls |

---

## 6. Search Dates, Filters and Actual Retrieval Counts

### 6.1 Counts recorded so far (pilot only)

| Source | Exact query | Date run | Filters | Records |
|---|---|---|---|---|
| OpenAlex | `title_and_abstract.search: sarcasm AND "language model"` | 24 Nov 2026 | from 2023-01-01 | 489 |
| OpenAlex | `title_and_abstract.search: sarcasm AND "large language model"` | 24 Nov 2026 | from 2023-01-01 | 317 |
| OpenAlex | `title_and_abstract.search: irony AND "large language model"` | 24 Nov 2026 | from 2023-01-01 | 150 |
| OpenAlex | `title_and_abstract.search: sarcasm AND ChatGPT` | 24 Nov 2026 | from 2023-01-01 | 48 |

These overlap each other and cover only part of theme T5, so they cannot be summed. Their use is indicative: the full ten-theme search will very likely exceed 1,000 raw records across databases, so the target of 900–1,000 should be reachable, and some strings may need tightening. That will only be known once the real searches are run.

### 6.2 Counts not yet available

Every database row on Sheet 1 has **Records Retrieved** blank and highlighted. These are filled only when a search is actually run and exported.

### 6.3 Filters (all databases)

English language; journal articles and conference papers (workshops included); preprints allowed but flagged; subject area computer science where the database supports it; publication period as in Section 7.3.

---

## 7. Eligibility Criteria

### 7.1 Inclusion (all must hold)

| # | Criterion |
|---|---|
| I1 | Within the theme's publication period (Section 7.3), or a foundational study identified by citation searching |
| I2 | Text-based, or reports text-only results separately |
| I3 | Addresses at least one of: sentiment analysis, sarcasm/irony detection, intended or implicit sentiment, pragmatic interpretation; **or**, for T9 only, encoder–LLM collaboration/routing evaluated on a text-classification task |
| I4 | Reports a method, dataset, evaluation framework or empirical results with enough detail for critical analysis |
| I5 | Peer-reviewed article or conference/workshop paper, or an arXiv preprint (flagged) |
| I6 | Written in English (the language *studied* may be any language) |

### 7.2 Exclusion codes (used in the workbook)

| Code | Reason |
|---|---|
| EX1 | Not relevant to research objectives |
| EX2 | Does not address sentiment or sarcasm (or T9 routing for classification) |
| EX3 | Keywords present but no meaningful methodological relevance |
| EX4 | Insufficient methodological information |
| EX5 | Duplicate record |
| EX6 | Non-scholarly source |
| EX7 | Full text unavailable (recorded separately as "not retrieved") |
| EX8 | Outside predefined scope: multimodal-only; sarcasm generation only; LLM used only as annotator/augmenter; routing studies outside classification (QA, code, maths) |
| EX9 | Cannot be bibliographically verified |

A study is **not** excluded for studying a language other than Sinhala.

### 7.3 Publication period

| Scope | Period | Rationale |
|---|---|---|
| LLM, RAG, multi-agent, hybrid/routing (T5–T9) | Jan 2023 – search date | Instruction-tuned LLM work on these tasks begins in 2023 |
| Sinhala, code-mixed, encoders, sarcasm-aware SA, bias (T1–T4, T10) | Jan 2019 – search date | Covers the transformer era for low-resource languages |
| Foundational studies (e.g., Joshi et al., 2015; Maynard & Greenwood, 2014; Ivanko & Pexman, 2003) | Any year | Kept through the previous-studies arm and citation searching, labelled "foundational" |

---

## 8. Quality and Relevance Appraisal Framework (qualitative, no arbitrary scores)

Each full-text-assessed study is classified into one relevance category and given qualitative notes on evidence strength.

| Relevance category | Definition |
|---|---|
| **Directly relevant** | Same task (sarcasm-aware sentiment or intended-sentiment resolution) **or** same setting (Sinhala/Singlish, or LLM/hybrid for sarcasm) |
| **Methodologically relevant** | Different task or language, but supplies a method or evaluation design the study uses (routing, RAG, multi-agent decomposition, oracle or subset evaluation) |
| **Foundational / theoretical** | Defines constructs (incongruity, intended vs perceived sarcasm) |
| **Supporting background** | Context only; kept to a minimum |

**Evidence-strength notes (recorded as text on Sheet 5):** peer-reviewed vs preprint; dataset size and domain; fine-tuned baseline present; variance or significance reported; ablation reported; prompts and model versions reported (LLM studies); routing rule, routed share and cost reported (hybrid studies); whether results are **detection** or **resolution**. These notes determine how much weight a study carries in the synthesis; they are not summed into a score.

---

## 9. What Is Needed for Phase 3 (please provide)

**Choose option A, B, or both.**

### Option A — database exports from your library access (strongest for a journal)

Run each string from Sheet 1 and export **all** results with abstracts.

| Database | Export format | Notes |
|---|---|---|
| Scopus | CSV — tick *Citation information*, *Bibliographical information*, *Abstract & keywords* | One file per theme (T1…T10) |
| Web of Science (if available) | Tab-delimited, *Full Record* | Batches of 1,000 |
| IEEE Xplore | CSV | Max 2,000 per export |
| ACM DL | BibTeX (check abstracts are included) | — |
| ScienceDirect | RIS with abstracts | 100 per page |
| ACL Anthology | Download `anthology+abstracts.bib.gz` from aclanthology.org | I run the strings over it |
| Google Scholar (optional) | Publish or Perish CSV, 200 per string | Supplementary |

Name files `<Database>_<Theme>_<YYYYMMDD>.<ext>` (e.g., `Scopus_T5_20261125.csv`) and upload them here. Also note the date each search was run and any filter you changed. I will then fill Sheet 1 counts and import every record into Sheet 2.

### Option B — let me run the open-index searches from your computer

Open this chat in the Claude desktop app and use **Add folder** to connect an empty folder (e.g., `SLR_exports`). I can then fetch OpenAlex, arXiv and the ACL Anthology bibliography from your machine and save the raw files there. That avoids the rate limits I hit here, and every record keeps its full metadata and abstract. This covers open indexes only; Scopus, WoS, IEEE and ACM still need option A.

### Also needed

1. The source of **"Song et al., 2026"**, and PDFs or DOIs for **Tasnim & Sultana (2023)**, **Hansaka & Sumanathilaka (2025)** and **Premachandra et al. (2025)**.
2. Later, at Phase 6: full-text PDFs for any paper I cannot retrieve openly. I will list them by Record ID.

---

## 10. Phase Report

| Phase | Completed work | Actual counts | Unresolved issues | Next action |
|---|---|---|---|---|
| 1 Inventory and verification | All 52 existing items checked | V 30 · V* 13 · P 3 · U 2 · G 2 · own 2; provisional Retain 44 / Exclude 6 / Pending 2 | Song 2026, Tasnim & Sultana 2023 unverified; Chathuranga year conflict | Your input on the three unverified items |
| 2 Strategy and criteria | 10 themes; 94 database-specific strings; eligibility codes EX1–EX9; qualitative appraisal framework; workbook built (formula-driven PRISMA summary, 0 formula errors) | 4 OpenAlex pilot counts (489 / 317 / 150 / 48) | OpenAlex unusable for bulk retrieval from this workspace | — |
| 3 Retrieval | **Not started** | 0 database records; 40 other-methods candidates (unscreened) | Needs exports (Option A) and/or a connected folder (Option B) | **Waiting for you** |
| 4–9 | Not started | — | Depend on Phase 3 | — |

The PRISMA Summary sheet currently reads: previous studies retained **44**; records from databases **0**; other methods **40**; new studies included **0**. Check 1 correctly shows *"NOT YET COMPLETE – 40 record(s) without a title/abstract decision"*.

---

*Sources consulted for verification (24 Nov 2026): OpenAlex API; ACL Anthology; arXiv; Crossref; DBLP; publisher pages (Springer, IEEE Xplore, Elsevier/Data in Brief, PLOS, CEUR-WS); institutional repositories (University of Moratuwa, SLIIT, Uva Wellassa University, Sheffield Hallam, Lancaster, UMBC). Record-level sources are given in the workbook, Sheets 2 and 8.*
