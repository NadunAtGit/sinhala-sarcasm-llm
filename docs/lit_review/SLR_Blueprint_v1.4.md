# Blueprint: Publishable Systematic Literature Review (SLR)

## **Sarcasm-Aware Sentiment Analysis of Sinhala Social Media Texts: Handling Irony and Context to Improve Accuracy in Low-Resource Language NLP**

> **This document is a writing blueprint only. It does not constitute the SLR itself.**
> Every section below is a guide for what to write, how deep to go, and why — not a summary of literature.

---

## Table of Contents

1. [Overall SLR Structure](#1-overall-slr-structure)
2. [Logical Content Flow](#2-logical-content-flow)
3. [Scope Definition](#3-scope-definition)
4. [Detailed Section Breakdown](#4-detailed-section-breakdown)
5. [Thematic Organization](#5-thematic-organization)
6. [Critical Synthesis Strategy](#6-critical-synthesis-strategy)
7. [Organization of Literature](#7-organization-of-literature)
8. [Developing the Research Gap](#8-developing-the-research-gap)
9. [Recommended Figures and Tables](#9-recommended-figures-and-tables)
10. [Writing Guidelines](#10-writing-guidelines)
11. [Common Mistakes to Avoid](#11-common-mistakes-to-avoid)
12. [Practical Writing Roadmap](#12-practical-writing-roadmap)
13. [Evidence and Citation Protocol (Execution Mode)](#13-evidence-and-citation-protocol-execution-mode)
14. [Required Output Format for Every Section](#14-required-output-format-for-every-section)
15. [Citation Discipline, Findings-Oriented Writing, and Synthesis Quality](#15-citation-discipline-findings-oriented-writing-and-synthesis-quality)
16. [Findings Extraction Protocol and Overcitation Hard Rules](#16-findings-extraction-protocol-and-overcitation-hard-rules) ⬅ *NEW v1.4*

---

## 1. Overall SLR Structure

### Recommended Structure (PRISMA-Aligned, Problem-Driven)

The structure below is recommended over a purely topic-survey layout because it anchors every section to the central research problem — sarcasm-aware sentiment analysis for Sinhala — rather than treating the review as a general NLP survey.

```
1. Introduction
   1.1 Research Context and Motivation
   1.2 Problem Statement
   1.3 Objectives of the Review
   1.4 Scope and Boundaries
   1.5 Structure of the Review

2. Review Methodology
   2.1 Research Questions
   2.2 Search Strategy
   2.3 Inclusion and Exclusion Criteria
   2.4 Quality Assessment
   2.5 Data Extraction and Synthesis Approach

3. Sentiment Analysis: Foundations and Evolution
   3.1 Task Definition and Core Challenges
   3.2 Traditional (Lexicon- and ML-Based) Approaches
   3.3 Deep Learning Approaches
   3.4 Transformer-Based Approaches
   3.5 Limitations of Conventional Sentiment Analysis for Figurative Language

4. Sarcasm and Irony: Nature, Detection, and Challenges
   4.1 Linguistic Characterization of Sarcasm and Irony
   4.2 Sarcasm Detection: Task Formulation
   4.3 Feature Engineering Approaches
   4.4 Deep Learning and Contextual Approaches
   4.5 Multimodal and Cross-Modal Sarcasm Detection
   4.6 Limitations Relevant to Sentiment Analysis Integration

5. Sarcasm-Aware Sentiment Analysis
   5.1 Why Conventional Sentiment Analysis Fails on Sarcastic Texts
   5.2 Pipeline vs. Joint vs. End-to-End Approaches
   5.3 Context Modeling for Sarcasm Resolution
   5.4 Transformer and LLM-Based Sarcasm-Aware Sentiment Systems
   5.5 Evaluation Benchmarks and Metrics
   5.6 Persistent Limitations

6. Low-Resource NLP: Challenges and Strategies
   6.1 Defining Low-Resource in NLP
   6.2 Data Scarcity and Its Effect on Sentiment and Sarcasm Models
   6.3 Transfer Learning and Cross-Lingual Strategies
   6.4 Multilingual Transformer Models
   6.5 Limitations of Existing Strategies for Morphologically Complex Languages

7. Sinhala NLP: Sentiment Analysis and Sarcasm
   7.1 Characteristics of the Sinhala Language Relevant to Sentiment and Sarcasm
   7.2 Existing Sinhala Sentiment Analysis Research
   7.3 Sinhala Datasets for Sentiment Analysis
   7.4 Sinhala Social Media Language (Code-Switching, Transliteration, Colloquialisms)
   7.5 Sinhala Sarcasm and Irony: Existing Research
   7.6 Gaps in Sinhala Sarcasm-Aware Sentiment Analysis

8. Critical Synthesis
   8.1 Comparative Analysis of Methods Across Resource Levels
   8.2 Comparative Analysis of Datasets
   8.3 Evaluation Metric Inconsistencies and Their Implications
   8.4 Convergence of Evidence: What Works and Why
   8.5 Divergence and Contradictions in the Literature
   8.6 Cross-Cutting Limitations

9. Research Gap Analysis
   9.1 From Synthesis to Gap: Methodological
   9.2 From Synthesis to Gap: Data and Resource
   9.3 From Synthesis to Gap: Language-Specific
   9.4 Positioning the Proposed Research

10. Conclusion
    10.1 Summary of Key Findings
    10.2 Justification for the Proposed Research
    10.3 Limitations of This Review
    10.4 Future Directions
```

### Why This Structure?

- **Sections 3–5** build from sentiment analysis → sarcasm detection → their integration, which is the causal intellectual chain that justifies the research problem.
- **Section 6** (Low-Resource NLP) is positioned *after* the core technical problem is established, so it functions as a constraint on solutions rather than general background.
- **Section 7** (Sinhala) is placed *last among the literature sections*, ensuring that Sinhala-specific work is contextualised by what has been done globally — avoiding the trap of reviewing Sinhala NLP in isolation.
- **Section 8** (Critical Synthesis) separates the narrative review from the analytical layer, which is where many SLRs fail.
- **Section 9** (Research Gap Analysis) emerges naturally from Section 8 rather than being asserted without evidence.

### Proportion Guidelines

> **Page-limit note (v1.3):** Sections 3, 4, and 6 are contextual background only — compress them. Section 7 (Sinhala NLP) is the highest-priority section and receives the largest allocation. Section 8 (Critical Synthesis) is significantly reduced from earlier versions; it must be tight and analytical, not expansive.

| Section | Approximate % of Word Count | Priority |
|---|---|---|
| Introduction | 4% | Low |
| Methodology | 4% | Low |
| Sentiment Analysis (Sec. 3) | 8% | Background — compress |
| Sarcasm & Irony (Sec. 4) | 8% | Background — compress |
| Sarcasm-Aware SA (Sec. 5) | 13% | Core — maintain depth |
| Low-Resource NLP (Sec. 6) | 7% | Background — compress |
| Sinhala NLP (Sec. 7) | **22%** | **Highest priority — maximum depth** |
| Critical Synthesis (Sec. 8) | **8%** | **Reduced — analytical only, no re-narration** |
| Research Gap Analysis (Sec. 9) | 9% | High — precise and traceable |
| Conclusion | 3% | Low |

**Rebalancing rationale:** Sections 3, 4, and 6 provide context for the Sinhala problem — they do not constitute the contribution. Every word saved in these sections is reallocated to Section 7, which is the empirically specific, research-problem-facing core. Section 8 is reduced because at this page budget it must present only emergent cross-section conclusions, not re-describe findings already covered in Sections 3–7.

---

## 2. Logical Content Flow

### Recommended Narrative Arc

The ideal flow follows an **expanding funnel → convergence → gap** pattern:

```
[PROBLEM FRAMING]
1. Introduction
   ↓ Establishes: Why does sarcasm break sentiment analysis? Why does this matter for Sinhala?

[METHODOLOGICAL TRANSPARENCY]
2. Review Methodology
   ↓ Establishes credibility and reproducibility before any content is reviewed.

[THE CORE PROBLEM: What Is SA, and Why Does It Fail?]
3. Sentiment Analysis: Foundations and Evolution
   ↓ Establishes what SA does well — creating the baseline for understanding failure.

[THE DISRUPTOR: What Makes Sarcasm Different?]
4. Sarcasm and Irony: Nature, Detection, and Challenges
   ↓ Sarcasm is introduced not as a side topic but as the specific phenomenon that breaks SA.

[THE INTERSECTION: The Central Research Area]
5. Sarcasm-Aware Sentiment Analysis
   ↓ This is the direct target of the review. What has been attempted globally? What remains unsolved?

[THE CONSTRAINT: Why Existing Solutions Cannot Simply Be Applied]
6. Low-Resource NLP
   ↓ Existing sarcasm-aware SA systems were built for high-resource languages. This section explains why they fail to transfer directly.

[THE SPECIFIC CASE: What Exists for Sinhala?]
7. Sinhala NLP: Sentiment Analysis and Sarcasm
   ↓ Now that global methods and their limitations are established, what exists for Sinhala — and what does not?

[THE ANALYSIS: Making Sense of the Evidence]
8. Critical Synthesis
   ↓ Aggregates findings across sections into a coherent analytical picture.

[THE DESTINATION: The Research Gap]
9. Research Gap Analysis
   ↓ The gap is now earned, not asserted. Every gap claim is backed by synthesis from Section 8.

[THE CLOSE]
10. Conclusion
```

### Why This Flow Is Stronger Than Alternatives

An alternative flow (e.g., beginning with Sinhala NLP broadly) risks becoming a survey of all Sinhala NLP, losing focus on sarcasm-aware sentiment analysis. The recommended flow keeps the research problem as the spine throughout.

---

## 3. Scope Definition

### Topics That MUST Be Covered

| Topic | Reason for Inclusion |
|---|---|
| Sentiment analysis methods (lexicon, ML, DL, transformer) | Without understanding SA, readers cannot grasp what sarcasm disrupts |
| Sarcasm and irony: linguistic nature and computational detection | Directly constitutes one half of the research problem |
| Sarcasm-aware sentiment analysis (pipeline, joint, end-to-end) | The central technical contribution area of the review |
| Context modeling for figurative language | Required for sarcasm resolution; underpins proposed methods |
| Transformer models (BERT, RoBERTa, XLM-R, multilingual variants) | Dominant paradigm in sarcasm-aware SA |
| LLM-based approaches to sentiment and sarcasm | State-of-the-art and must be critically assessed |
| Low-resource NLP strategies (transfer learning, cross-lingual, augmentation) | Core constraint on applying global methods to Sinhala |
| Sinhala language characteristics relevant to SA and sarcasm | Essential for contextualising the specific problem |
| Sinhala sentiment analysis datasets and methods | Required to establish what exists before identifying gaps |
| Sinhala sarcasm research (however limited) | Directly relevant; absence of work is itself a finding |
| Evaluation metrics for SA and sarcasm detection | Critical for comparing studies and identifying limitations |

### Topics That Should Receive Only Brief Discussion

| Topic | Reason for Brief Treatment |
|---|---|
| General history of NLP | Only 1–2 sentences to establish context; not the focus |
| Multimodal sarcasm detection (image, audio) | Mention that it exists; exclude detail unless text-modality insights are transferable |
| Aspect-based sentiment analysis | Brief mention; only if relevant to sarcasm-aware aspect-level work |
| Sinhala morphological analysis / POS tagging | Mention only as a feature-engineering prerequisite for SA; do not elaborate |
| Cross-lingual datasets (not Sinhala-specific) | Only as evidence for multilingual transfer approaches |

### Topics That Should Be EXCLUDED

| Topic | Reason for Exclusion |
|---|---|
| Sinhala OCR, handwriting recognition | Entirely unrelated to sarcasm-aware SA |
| Sinhala machine translation | Not relevant unless translation is used as a method in SA |
| Sinhala speech recognition (ASR) | Different modality; out of scope |
| Sinhala chatbots and dialogue systems | Different task; do not include |
| Sinhala question answering, text summarization | Different tasks; do not include |
| Sinhala information retrieval | Out of scope |
| Computational linguistics theory (formal grammars, parsing) | Too general; only include if directly used in reviewed methods |
| Social media analysis unrelated to SA or sarcasm | Out of scope |
| Hate speech detection (unless sarcasm overlap is explicitly studied) | Adjacent task; exclude unless integrated with sarcasm-aware SA |

**Why strict exclusion improves quality:** A focused SLR scores higher on perceived contribution because reviewers can clearly see the review has mastered a specific territory rather than skimming a broad one. Every excluded section is space returned to the core research problem.

---

## 4. Detailed Section Breakdown

---

### Section 1: Introduction

**Purpose:** Frame the research problem, establish its significance, and set the boundaries of the review.

**Key concepts to develop:**
- The high-stakes consequences of sarcasm-induced misclassification in sentiment analysis (use concrete examples: product reviews, social media monitoring)
- The particular vulnerability of sentiment systems to figurative language
- Why Sinhala is a meaningful and underserved case — not just because it is low-resource, but because sarcasm is culturally embedded in Sinhala social media discourse
- The gap between what exists globally and what exists for Sinhala

**Expected depth:** Concise. No detailed methodology review here.

**Recommended evidence:** Motivating statistics (e.g., Sinhala internet user growth, prevalence of sarcastic content in Sinhala social media), foundational problem statements.

**Typical mistakes:**
- Spending 3+ paragraphs on general NLP history
- Defining sentiment analysis in detail here (belongs in Section 3)
- Making gap claims without yet establishing evidence (premature)

**Transition to next section:** Close by stating that this review follows a systematic methodology; lead naturally into Section 2.

---

### Section 2: Review Methodology

**Purpose:** Establish the scientific credibility and reproducibility of the review process.

**Key concepts to develop:**
- Explicit research questions (e.g., RQ1: What sarcasm-aware SA methods have been proposed? RQ2: What are the performance benchmarks? RQ3: What methods exist for low-resource languages? RQ4: What exists specifically for Sinhala?)
- Search databases (ACL Anthology, IEEE Xplore, ACM Digital Library, Google Scholar, Scopus)
- Search strings (combine terms: "sarcasm detection," "sentiment analysis," "low-resource," "Sinhala," "figurative language," "irony")
- Inclusion criteria (publication year range, peer-reviewed, English-language, relevant to the research questions)
- Exclusion criteria (out-of-scope tasks, non-peer-reviewed, insufficient detail)
- PRISMA flow diagram
- Quality assessment criteria

**Expected depth:** Systematic and precise. Every methodological decision should be justified.

**Typical mistakes:**
- Omitting this section entirely (reduces credibility in top journals)
- Vague search strings
- No mention of how papers were screened for quality

**Transition:** State that the following sections synthesise findings from the selected literature, organized thematically.

---

### Section 3: Sentiment Analysis — Foundations and Evolution

**Purpose:** Build a technically grounded understanding of SA as the system that sarcasm disrupts. Readers need to understand what SA achieves and how before understanding why sarcasm breaks it.

**Key concepts to develop:**
- Task formulation (document-level, sentence-level, aspect-level)
- Lexicon-based methods: dictionaries, sentiment lexicons (SentiWordNet, VADER), their rigid polarity assumptions
- Machine learning approaches: SVM, Naïve Bayes, feature engineering (n-grams, TF-IDF)
- Deep learning: CNNs, LSTMs, attention mechanisms — shift from hand-crafted features to learned representations
- Transformer-based SA: BERT, RoBERTa, ELECTRA, domain-specific pre-trained models — paradigm shift
- LLM-based SA: GPT-series, instruction-tuned models — capability and limitations
- Core evaluation metrics: Accuracy, F1, Macro/Micro averaging

**Thematic organisation within this section:** Chronological/methodological — from lexicon to transformers — showing how each addresses limitations of the prior approach.

**Expected depth:** ⚠️ **COMPRESS (v1.3).** This is background, not contribution. Each paradigm (lexicon, ML, DL, transformer) should be covered in 2–4 sentences maximum, focused entirely on what it fails to do with figurative language. Do not explain how these methods work — only what they assume and where those assumptions break. Total target: 3–4 short paragraphs.

**Do NOT discuss here:** Sarcasm, Sinhala, low-resource NLP, social media specifics.

**Typical mistakes:**
- Describing every SA paper individually rather than synthesising by approach
- Over-explaining BERT architecture (one sentence is enough; focus on its SA limitations)
- Writing a textbook chapter on DL instead of a 2-sentence findings summary per paradigm
- Exceeding the word allocation — cut aggressively; everything saved here goes to Section 7

**Transition:** End with a single clear statement: conventional SA systems assume polarity-congruence in language — an assumption that sarcasm systematically violates. This sets up Section 4.

---

### Section 4: Sarcasm and Irony — Nature, Detection, and Challenges

**Purpose:** Establish sarcasm as a specific, well-defined linguistic phenomenon and review the computational approaches to detecting it.

**Key concepts to develop:**
- Linguistic definitions of sarcasm, irony, and their overlap; why the boundary matters computationally
- Why sarcasm is not just negation: it requires pragmatic and contextual reasoning
- Sarcasm cues: hyperbole, incongruity, sentiment-context mismatch, prosody (in text: punctuation, emojis, capitalization)
- Feature-based detection: sentiment incongruity, sentiment reversal patterns
- Sequence models (LSTM, BiLSTM) for sarcasm
- Transformer-based sarcasm detection: fine-tuned BERT, contrastive learning
- Context-aware models: incorporating conversational context, user history, prior utterances
- Multimodal approaches (mention briefly; focus on text-modality insights)
- Cross-domain generalisation challenges
- Annotator disagreement problem in sarcasm datasets

**Expected depth:** ⚠️ **COMPRESS (v1.3).** Like Section 3, this is background. Cover each detection paradigm in 2–4 sentences, focused on what the method achieves and — more importantly — what it fails to handle (especially implicit sarcasm). Do not explain model architectures in detail. The annotator disagreement problem and cross-domain generalisation challenges are the two most directly relevant findings; give these more space than algorithmic descriptions. Total target: 4–5 short paragraphs.

**Do NOT discuss here:** Sentiment analysis results, Sinhala, low-resource settings.

**Typical mistakes:**
- Treating sarcasm detection as a solved problem (it is not)
- Spending more words on architecture descriptions than on reported limitations
- Describing dataset papers as methodology papers
- Ignoring the annotation disagreement problem, which is highly relevant to Sinhala work
- Exceeding the compressed word allocation — if it reads like a sarcasm detection survey, cut it

**Transition:** Sarcasm detection has been studied extensively in English. But detection alone is insufficient — sarcasm must be incorporated into sentiment analysis pipelines to reverse the erroneous polarity. This leads to Section 5.

---

### Section 5: Sarcasm-Aware Sentiment Analysis

**Purpose:** This is the intellectual core of the review. It synthesises work that directly addresses the central research problem: integrating sarcasm understanding into sentiment systems.

**Key concepts to develop:**
- Why sarcasm-aware SA is harder than sarcasm detection alone (detection is binary; SA must correct polarity)
- Three integration paradigms:
  - **Pipeline:** Detect sarcasm → apply polarity reversal → run SA
  - **Joint learning:** Multi-task learning for sarcasm and sentiment simultaneously
  - **End-to-end:** A single model that learns sarcasm-sentiment interaction without explicit decomposition
- Context modeling: how much context is needed? What types of context help? (Prior turns, author history, topic context)
- Transformer models: how BERT and derivatives have been adapted for sarcasm-aware SA
- LLM-based approaches: prompting strategies, chain-of-thought, zero-shot vs. few-shot for sarcasm-aware SA
- Datasets used: SemEval benchmarks, SARC (Reddit), iSarcasm — their strengths and limitations
- Evaluation: the metrics challenge — comparing pipeline vs. joint models requires careful metric choice

**Expected depth:** This section warrants the greatest technical depth.

**Do NOT discuss here:** Low-resource challenges, Sinhala.

**Typical mistakes:**
- Treating Section 5 as a continuation of Section 4 (sarcasm detection) rather than a separate integration challenge
- Not distinguishing pipeline from joint from end-to-end approaches
- Ignoring the dataset-method coupling problem (models are often evaluated on the same data they were designed for)

**Transition:** The methods reviewed in Section 5 have been developed primarily for high-resource languages, especially English. Applying them in a low-resource context introduces a different class of challenges. This leads to Section 6.

---

### Section 6: Low-Resource NLP — Challenges and Strategies

**Purpose:** Explain why existing sarcasm-aware SA methods cannot be directly applied to Sinhala, and what strategies have been developed for low-resource languages.

**Key concepts to develop:**
- Defining "low-resource": insufficient labelled data, lack of pre-trained models, limited linguistic tools
- Impact on SA: small training sets lead to overfitting; sarcasm models particularly data-hungry
- Transfer learning strategies: fine-tuning multilingual models, cross-lingual transfer
- Multilingual pre-trained models: mBERT, XLM-R, IndicBERT — their coverage, limitations for morphologically complex languages
- Data augmentation strategies: back-translation, paraphrasing, EDA, synthetic data generation (LLMs as augmenters)
- Few-shot and zero-shot learning for low-resource SA
- Active learning and semi-supervised approaches
- Morphological complexity as a compounding factor (relevant to Sinhala)

**Expected depth:** ⚠️ **COMPRESS (v1.3).** This is the most compressible section in the SLR. Its sole function is to explain why global sarcasm-aware SA methods cannot be directly transplanted to Sinhala. Cover only: (1) what makes a language low-resource and why that matters specifically for sarcasm models, and (2) what the most relevant strategies (cross-lingual transfer, XLM-R, few-shot adaptation) achieve and where they fail for morphologically complex, code-mixed languages. All other multilingual NLP content should be cut. Total target: 3–4 tight paragraphs.

**Do NOT discuss here:** Sinhala-specific work (save for Section 7). General cross-lingual NLP surveys, non-sentiment tasks, or strategies not applicable to sarcasm or Sinhala.

**Typical mistakes:**
- Making this section a general survey of multilingual NLP
- Including transfer learning strategies that are not relevant to sarcasm or Sinhala
- Ignoring the interaction between morphological complexity and transfer learning
- Not ending with a clear statement of why these strategies are insufficient for Sinhala sarcasm-aware SA

**Transition:** Armed with a targeted understanding of global strategies and their limitations, the review now examines what has been specifically done for Sinhala.

---

### Section 7: Sinhala NLP — Sentiment Analysis and Sarcasm

**Purpose:** Critically examine everything that exists for Sinhala in the specific areas relevant to the research problem. This is the highest-priority section of the SLR. It is where the review's contribution is most visible, because it is where the gap between global capability and Sinhala-specific reality is documented with the greatest precision.

> ⭐ **MAXIMUM DEPTH (v1.3).** Space saved from Sections 3, 4, and 6 is reallocated here. Every Sinhala-relevant study should be treated analytically and at length. Do not compress this section.

---

**7.1 Sinhala Language Characteristics Relevant to SA and Sarcasm**

*Depth: Moderate. Sufficient to justify why Sinhala requires dedicated treatment, not to teach linguistics.*

- Morphological richness: agglutinative features and verb morphology — what this means for tokenisation and embedding quality in SA models
- Sinhala-Singlish code-switching in social media: how it degrades monolingual and multilingual model performance
- Script variation: Sinhala script vs. Romanised Sinhala — what this means for preprocessing and model coverage
- Dialectal and register variation in social media vs. formal text — why news-domain training data does not generalise
- How these features compound the sarcasm detection problem specifically (sarcasm in Singlish relies on culturally encoded signals that no pre-training corpus captures)

*Target: 2–3 paragraphs. Each paragraph should connect the linguistic feature directly to its implication for SA or sarcasm detection — not just describe the feature.*

---

**7.2 Existing Sinhala Sentiment Analysis Research**

*Depth: High. Treat each study analytically: what it found, what method it used, what its specific limitations are.*

- Lexicon-based approaches: what accuracy was achieved, what formal domains were used, and why the lexicon fails on informal/sarcastic text
- ML-based Sinhala SA: feature engineering used, datasets, reported performance, limitations explicitly stated by authors
- Deep learning Sinhala SA (LSTM, BiLSTM, CNN): performance gains over ML baselines, remaining failure modes
- Transformer-based Sinhala SA: XLM-R, SinBERT, SinhalaBERTo — best reported metrics, evaluation conditions, acknowledged limitations
- Critical cross-study comparison: What evaluation criteria were used? Are the benchmarks comparable? What domain were the training and test sets drawn from? How robust are the accuracy claims given dataset size and class balance?

*Target: 4–5 paragraphs. This is the most analytically dense subsection. Every study should be placed in relation to others — not described in isolation.*

---

**7.3 Sinhala Datasets for Sentiment Analysis**

*Depth: High. Use a table (Table 4, as defined in Section 9 of this blueprint) to anchor the prose comparison.*

- Inventory all existing datasets: name, size, domain, annotation scheme, class labels, availability
- Critically assess each: Is the domain representative of real social media use? Is annotation quality documented (IAA scores)? Is the dataset publicly available?
- Identify the formal-domain bias: most datasets are drawn from news comments — not social media — making trained models structurally blind to informal sarcastic expression
- Identify the sarcasm-annotation gap: no existing Sinhala dataset contains sarcasm labels in any form
- Identify the scale gap: existing datasets are small relative to what transformer fine-tuning requires for robust generalisation

*Target: 3–4 paragraphs plus Table 4.*

---

**7.4 Sinhala Social Media Language**

*Depth: Moderate-high. Focus on findings from reviewed studies about how Singlish and code-mixing affect NLP systems — not linguistic description for its own sake.*

- Documented characteristics of Sinhala social media text: informal, code-mixed, emoji-heavy, non-standardised spelling
- What reviewed studies found when they applied NLP tools to social media text vs. news text — specific performance differences
- Why standard Sinhala NLP tools (trained on formal text) fail when applied to social media registers
- The sarcasm-specific implication: sarcasm in Sinhala social media is encoded in Singlish expressions, community-specific slang, and emoji conventions that carry ironic weight only within the Sinhala-speaking community — none of which is represented in any pre-training corpus

*Target: 2–3 paragraphs. Ground every claim in reviewed studies; do not speculate about Sinhala social media characteristics that are not documented in the literature.*

---

**7.5 Sinhala Sarcasm and Irony Research**

*Depth: High. Even if the literature is sparse, this subsection must be exhaustive and analytical — the absence of work is itself a primary finding of the SLR.*

- Honest, complete account of every study that touches sarcasm or irony in a Sinhala context, however peripherally
- For each study found: what method was used, what data, what results, what limitations were stated
- If no dedicated Sinhala sarcasm study exists: document this explicitly, explain what is known about how sarcasm manifests in Sinhala digital discourse from adjacent work (offensive language, sentiment analysis papers that mention sarcasm as a future direction)
- Characterise the absence: is it due to data scarcity, lack of researcher attention, tool unavailability, or annotation difficulty? Each cause has a different implication for the proposed research.

*Target: 2–3 paragraphs minimum. If very few studies exist, use the space to analytically characterise the gap rather than padding with general content.*

---

**7.6 Convergent Gap Analysis for Sinhala**

*Depth: Focused. This is the bridge between Section 7 and Section 9.*

- Summarise what has been established for Sinhala (from subsections 7.2–7.5)
- Enumerate precisely what is missing: no sarcasm corpus, no sarcasm-aware SA framework, no evaluation benchmark, no characterisation of Sinhala sarcasm markers
- Connect directly to the research objectives: each enumerated gap should correspond to one of the proposed research's contributions

*Target: 1–2 paragraphs. Do not introduce new evidence here — only synthesise what subsections 7.1–7.5 have already established.*

---

**Overall Section 7 typical mistakes:**
- Expanding into Sinhala OCR, ASR, MT, chatbots, QA, or summarisation — cut immediately
- Treating sparsity of Sinhala research as a reason to pad with general linguistic or NLP content
- Describing Sinhala studies without critically assessing their quality, dataset domain, or evaluation robustness
- Using subsection 7.1 (language characteristics) as an excuse for lengthy linguistic exposition — it must stay connected to SA and sarcasm implications throughout
- Failing to name specific datasets, specific accuracy figures, and specific limitations from specific studies

**Transition:** Having documented what exists globally (Sections 3–6) and with full analytical depth for Sinhala (Section 7), the review is now positioned to synthesise across all findings.

---

### Section 8: Critical Synthesis

**Purpose:** Present emergent analytical conclusions that only become visible when all sections (3–7) are read together. This section does not re-describe anything already covered — it draws cross-section conclusions.

> ⚠️ **SIGNIFICANTLY REDUCED (v1.3).** At the revised page budget, Section 8 is a tight analytical summary, not a full synthesis chapter. It must not re-narrate findings from Sections 3–7. Every sentence must present a conclusion that spans multiple sections and could not appear in any individual section.

**What Section 8 must deliver in compressed form:**

- **One cross-paradigm performance conclusion:** What does the trajectory from lexicon → ML → DL → transformer tell us about the sarcasm problem specifically? (1 paragraph)
- **One dataset-level conclusion:** What do the reviewed datasets collectively fail to cover — and what does that mean for Sinhala? (1 paragraph)
- **One evaluation inconsistency conclusion:** Why are cross-study comparisons unreliable, and what metric standard should apply to this research? (1 paragraph)
- **One Sinhala-specific cross-section conclusion:** What is the cumulative picture when global capability (Sections 3–6) is held against Sinhala reality (Section 7)? This is the most important paragraph in Section 8. (1–2 paragraphs)
- **One cross-cutting limitation statement:** What limitation appears across all reviewed paradigms and all resource levels? (1 paragraph)

**Total target: 5–6 paragraphs maximum. Each paragraph = one cross-section analytical conclusion, supported by grouped citations.**

**What Section 8 must NOT contain:**
- Re-descriptions of individual papers or methods (those belong in Sections 3–7)
- New literature not covered in Sections 3–7
- Subsection-by-subsection recaps of what was already discussed
- Paragraphs that could have appeared in any individual section

**Subsection consolidation:** The original six subsections (8.1–8.6) are collapsed into the five analytical paragraph targets above. Do not expand back into six separate subsections at the reduced word budget — it creates repetition.

**Typical mistakes:**
- Rewriting paper summaries instead of drawing cross-section conclusions
- Expanding back to original length by padding with section recaps
- Making synthesis claims without citing multiple sources
- Omitting the Sinhala-specific cross-section paragraph — this is the most critical output of Section 8

**Transition:** The synthesis establishes a convergent pattern of limitations. Section 9 derives specific, evidence-backed research gaps directly from these conclusions.

---

### Section 9: Research Gap Analysis

**Purpose:** Derive specific, evidence-backed research gaps and position the proposed research as the necessary response.

**Key concepts to develop:**
- Methodological gaps: no sarcasm-aware SA system designed for Sinhala; existing multilingual models underperform on morphologically complex, code-switched text
- Resource gaps: absence of a sarcasm-annotated Sinhala social media dataset for SA
- Language-specific gaps: Sinhala sarcasm has not been characterized computationally; its markers differ from English
- Evaluation gaps: no benchmark for Sinhala sarcasm-aware SA evaluation
- The proposed research: explicitly state how it addresses each identified gap

**Do NOT introduce new literature here.** All gap claims must be traceable to evidence presented in Sections 3–8.

**Typical mistakes:**
- Introducing gaps that were not foreshadowed in prior sections
- Generic gap statements ("more research is needed") without specificity
- Failing to connect gaps to the proposed research

---

### Section 10: Conclusion

**Purpose:** Close the review coherently; summarise without repetition; justify the proposed research.

**Key concepts to develop:**
- 3–4 paragraph summary of the most important findings
- Clear statement of justified research motivation
- Limitations of this review (e.g., language bias in accessed literature, possible omissions)
- Future directions beyond the proposed research

**Typical mistakes:**
- Rewriting the abstract
- Introducing new content
- Vague closing statements

---

## 5. Thematic Organization

### Recommended Thematic Grouping

Rather than paper-by-paper summaries, organize the literature into the following themes within each section:

| Theme | Location in Structure | Rationale |
|---|---|---|
| Evolution of SA methods | Section 3 | Methodological progression shows which assumptions sarcasm violates |
| Sarcasm as a linguistic phenomenon | Section 4.1 | Grounds computational work in linguistic reality |
| Computational sarcasm detection (method-by-method) | Sections 4.2–4.5 | Reveals the detection toolkit and its limits |
| Sarcasm-SA integration paradigms | Section 5.2 | The central methodological theme of the review |
| Context modeling | Section 5.3 | Cross-cutting theme linking sarcasm resolution and SA |
| Transformer/LLM approaches | Sections 5.4, 3.4 | Dominant paradigm; treated across SA and sarcasm sections |
| Low-resource strategies | Section 6 | Constraint theme; explains why transfer is non-trivial |
| Sinhala-specific (sentiment, data, sarcasm) | Section 7 | Specific case study within the global landscape |
| Dataset comparisons | Section 8.2, plus Fig/Table | Cross-section theme for synthesis |
| Evaluation metrics | Section 8.3 | Cross-section analytical theme |

### What to Avoid

Do not organize by paper author or publication year within sections. Chronological organization within sections is acceptable only where evolution of a method over time is the point being made.

---

## 6. Critical Synthesis Strategy

### From Description to Synthesis

Synthesis means making arguments about the literature, not reporting what papers say. The following strategies operationalise this:

**1. Comparative claims across multiple papers:**
> *Instead of:* "Paper X achieved 83% accuracy using BERT."
> *Write:* "Transformer-based models consistently outperform LSTM-based approaches in sarcasm-aware SA, with accuracy improvements of 5–12% across comparable benchmarks [X, Y, Z], attributable primarily to bidirectional context encoding."

**2. Identifying methodological patterns:**
Cluster papers by what they share (architecture, training strategy, data) and comment on the cluster's collective performance, shared weaknesses, or common assumptions.

**3. Identifying contradictions:**
Where two groups of papers reach opposite conclusions, explain *why* (e.g., different datasets, evaluation metrics, language domains) rather than simply reporting both findings.

**4. Evaluating quality of evidence:**
Not all papers carry equal weight. Distinguish between: published at top venues (ACL, EMNLP, NAACL, COLING) vs. workshops; large-scale evaluations vs. case studies; reproduced results vs. single-run benchmarks.

**5. Synthesis-by-dimension table:**
Construct tables comparing papers across dimensions (architecture, dataset, training strategy, best metric, reported limitation). Use these tables to drive prose synthesis.

### Dimensions for Comparative Synthesis

When synthesising SA and sarcasm-aware SA methods, compare across:

| Dimension | What to assess |
|---|---|
| Methodology | Rule-based / ML / DL / Transformer / LLM |
| Dataset | Language, size, domain, annotation scheme |
| Sarcasm treatment | None / pipeline / joint / end-to-end |
| Context modeling | None / local / conversational / author-level |
| Evaluation metric | Accuracy / F1 / Macro-F1 / AUC |
| Reported best result | And comparability conditions |
| Key limitation | Explicitly stated by authors |
| Language resource level | High / medium / low |

---

## 7. Organization of Literature

### Recommended Strategy: Thematic + Methodological (Hybrid)

For a corpus of 40–80 papers, pure chronological organization obscures important structural comparisons. Pure thematic organization can fragment closely related methodological developments. The hybrid approach organises primarily by theme, and within each theme, progresses methodologically from simpler to more sophisticated approaches.

| Strategy | Suitable For | Limitation |
|---|---|---|
| Thematic | Cross-paper comparison | Obscures temporal development |
| Methodological | Within-theme progression | Can repeat similar limitations |
| Chronological | Showing evolution | Poor for comparing contemporaneous approaches |
| Dataset-based | Resource-focused reviews | Misleads when methods > datasets |
| Architecture-based | Technical architecture surveys | Too narrow for an SLR |
| Language-based | Multilingual surveys | Would overemphasise Sinhala vs. global work |

**Recommended:** Thematic sections (as in the structure above), with methodological progression within each section, and dataset-based and architecture-based comparison handled through synthesis tables and figures.

---

## 8. Developing the Research Gap

### Gap Development Logic

Research gaps must be earned through the review, not asserted in the introduction. The following chain maps how evidence from each section contributes to gap identification:

```
Section 3 → Establishes that SA systems rely on polarity congruence.
  ↓
Section 4 → Establishes that sarcasm violates this assumption; detection is non-trivial.
  ↓
Section 5 → Establishes that integration attempts exist but are limited, especially for non-English.
  ↓
Section 6 → Establishes that low-resource constraints compound the problem for languages like Sinhala.
  ↓
Section 7 → Establishes that Sinhala SA research exists but ignores sarcasm; Sinhala sarcasm is unstudied computationally.
  ↓
Section 8 → Synthesises these findings into cross-cutting limitations.
  ↓
Section 9 → Derives specific, evidence-backed gaps.
  ↓
Proposed Research → Responds directly to each gap.
```

### Gap Claim Template

Each gap should be stated in a structured form:

1. **What exists:** [evidence from synthesis]
2. **What is missing:** [the specific gap]
3. **Why it matters:** [consequence of the gap for the field]
4. **How the proposed research addresses it:** [specific response]

This structure ensures every gap claim is grounded, specific, and actionable.

### Distinguishing Gap Types

| Gap Type | Description | Example |
|---|---|---|
| Methodological | No method exists for this task in this context | No sarcasm-aware SA model for Sinhala |
| Resource | No dataset exists | No sarcasm-annotated Sinhala SA dataset |
| Evaluative | No benchmark or inconsistent evaluation | No standardised evaluation for Sinhala SA with sarcasm |
| Linguistic | Language not computationally characterised | Sinhala sarcasm markers not identified |

---

## 9. Recommended Figures and Tables

### Figure 1: Timeline of Sentiment Analysis Methods

**Purpose:** Show the evolution from lexicon-based to transformer-based SA; place sarcasm-aware SA within this timeline.
**Placement:** Section 3, after 3.1 or as a section opener.
**Content:** Horizontal timeline from ~2002 to present; key milestones (SentiWordNet, first ML SA papers, LSTM SA, BERT, GPT-era SA); mark when sarcasm-aware SA emerged as a sub-field.

---

### Figure 2: Taxonomy of Sarcasm Detection Approaches

**Purpose:** Provide a visual map of the sarcasm detection landscape.
**Placement:** Section 4, after 4.1.
**Content:** Tree diagram: Sarcasm Detection → Feature-based (sentiment incongruity, pattern-based) / Sequence-based (LSTM, BiLSTM) / Transformer-based / Context-aware / Multimodal. Leaf nodes: key representative methods.

---

### Figure 3: Taxonomy of Sarcasm-Aware Sentiment Analysis Approaches

**Purpose:** The central visual taxonomy of the review — maps the integration paradigm landscape.
**Placement:** Section 5, after 5.1.
**Content:** Three branches: Pipeline / Joint / End-to-End. Under each: sub-approaches, representative architectures, key limitations.

---

### Table 1: Comparison of Key Sarcasm and SA Datasets

**Purpose:** Enable direct comparison of datasets used across reviewed studies.
**Placement:** Section 5.5 or Section 8.2.
**Columns:** Dataset name, Language, Domain, Size (examples), Sarcasm labels (Y/N), Sentiment labels (Y/N), Annotation method, Availability.

---

### Table 2: Comparison of Transformer Models Used in Sarcasm-Aware SA

**Purpose:** Synthesise which pre-trained models have been applied, under what conditions, and with what results.
**Placement:** Section 5.4 or Section 8.1.
**Columns:** Model, Language(s), Pre-training corpus, Used for SA / Sarcasm / Both, Best reported metric, Low-resource applicability.

---

### Table 3: Comparison of Evaluation Metrics Across Studies

**Purpose:** Expose inconsistency in evaluation practices; support the metric-gap argument.
**Placement:** Section 8.3.
**Columns:** Study, Task (SA / sarcasm / both), Metric(s) used, Dataset, Score reported.

---

### Table 4: Summary of Sinhala NLP Resources Relevant to SA

**Purpose:** Inventory what exists for Sinhala in the directly relevant resource categories.
**Placement:** Section 7.3.
**Columns:** Resource name/description, Type (dataset / lexicon / model), Task, Size, Availability, Quality notes.

---

### Figure 4: PRISMA Flow Diagram

**Purpose:** Document the paper selection process.
**Placement:** Section 2.
**Content:** Standard PRISMA: records identified → duplicates removed → screened → assessed for eligibility → included.

---

### Figure 5: Research Gap Map

**Purpose:** Visually connect the identified gaps to the proposed research.
**Placement:** Section 9 or as a closing figure.
**Content:** Matrix or concept map: Gap dimensions (methodological, resource, linguistic, evaluative) × Context (Global / Low-resource / Sinhala). Cells filled according to coverage; empty cells = gaps.

---

## 10. Writing Guidelines

### Maintaining Logical Flow

- Every section should begin with a sentence that connects to the previous section's conclusion.
- Every section should end with a sentence that anticipates the next section.
- Do not allow sections to be self-contained islands.

### Synthesising Evidence

- State the claim first; then cite supporting papers.
- Use phrases that signal synthesis: "Across the reviewed studies...", "A consistent pattern emerges...", "Notably, studies using [X] report higher..."
- Avoid: "Paper A says X. Paper B says Y. Paper C says Z."

### Avoiding Paper-by-Paper Descriptions

The test: could you remove any individual paper citation from your synthesis paragraph and still make the same claim? If yes, the synthesis is thematic. If no, you are summarising a specific paper.

### Balancing Breadth and Depth

- High-resource SA and sarcasm detection: breadth (synthesise clusters of papers, do not describe each)
- Sinhala-specific work: depth (there may be few papers; each deserves careful treatment, but still analytically)
- Sarcasm-aware SA (Section 5): depth (this is the core contribution area)

### Writing Critically

Critical writing means evaluating the quality of evidence, not just reporting it. Ask:
- How large was the dataset? Is the finding generalisable?
- Is the evaluation metric appropriate?
- Were the results reproduced, or are they single-run?
- Does the model's performance reflect the method or the data?

### Ensuring Smooth Transitions

Write transition sentences explicitly. Do not assume the reader will see the connection between sections. Transitions should reference what was just established AND what will be addressed next.

### Supporting Arguments with Evidence

Every claim of limitation, gap, or strength must cite at least 2–3 papers. A gap supported by a single paper is a weak gap. A gap supported by convergent evidence from multiple independent studies is a strong gap.

---

## 11. Common Mistakes to Avoid

| Mistake | Why It Reduces Quality | How to Avoid |
|---|---|---|
| Reviewing all of Sinhala NLP | Loses focus; reviewers see it as scope creep | Strictly apply the scope table in Section 3 |
| Excessive textbook explanations | Wastes space; adds no contribution | Define technical terms in 1–2 sentences; do not re-teach |
| Paper-by-paper summaries | Creates an annotated bibliography, not an SLR | Organise by theme; cite multiple papers per claim |
| Weak synthesis | Section 8 is the heart of the SLR; thin synthesis undermines the whole review | Allocate 15% of word count; use comparative tables |
| Poor transitions between sections | Sections feel disconnected; narrative coherence breaks | Write explicit transition sentences at the end of every section |
| Broad coverage with little depth | Reads as a survey, not an SLR | Prioritise the core sections (5, 7, 8, 9) over peripheral background |
| Repetition | Same points appear in multiple sections | Outline before writing; each concept should appear in exactly one section |
| Unsupported claims | Gap claims without literature evidence | Every gap needs 2+ converging citations |
| Unclear research gaps | Reviewers cannot see what the proposed research adds | Use the structured gap template in Section 8 |
| Introducing gaps in the introduction | Gaps should be earned, not asserted | State the research problem in the intro; derive gaps in Section 9 |
| Ignoring contradictions | Appears naïve; misses analytical opportunity | Explicitly discuss where studies disagree and why |
| Confusing sarcasm detection with sarcasm-aware SA | These are related but distinct tasks | Define the distinction precisely in Section 5.1 |
| Treating absence of Sinhala work as a gap without analysis | "No one has done this" is not a gap without understanding why | Analyse what structural and resource conditions have prevented the work |

---

## 12. Practical Writing Roadmap

### Suggested Writing Order

Writing sections in this order ensures each section is informed by the analytical work of the preceding ones, and that the most important sections receive attention first.

| Step | Section | Reason |
|---|---|---|
| 1 | Section 2: Methodology | Forces you to formalise your search before writing about results |
| 2 | Section 3: SA Foundations | Core background; easiest to write systematically |
| 3 | Section 4: Sarcasm Detection | Builds on Section 3's concepts |
| 4 | Section 5: Sarcasm-Aware SA | The central section; write with maximum depth |
| 5 | Section 7: Sinhala NLP | Write after global context is clear |
| 6 | Section 6: Low-Resource NLP | Position between global and Sinhala; write after both are drafted |
| 7 | Section 8: Critical Synthesis | Write only after all literature sections are drafted |
| 8 | Section 9: Research Gap Analysis | Write only after synthesis is complete |
| 9 | Section 10: Conclusion | Write last |
| 10 | Section 1: Introduction | Write last; only possible once the full argument is clear |

### Sections Requiring Greatest Depth (v1.3 priority order)

1. **Section 7: Sinhala NLP** — highest priority; maximum depth; no compression
2. **Section 5: Sarcasm-Aware SA** — core technical section; maintain depth
3. **Section 9: Research Gap Analysis** — must be precise and traceable
4. **Section 8: Critical Synthesis** — analytical only; tight and compressed

### Sections That Should Remain Concise (v1.3)

1. Section 1: Introduction (1–2 pages)
2. Section 2: Methodology (1–2 pages)
3. Section 3: Sentiment Analysis (2–3 pages maximum — background only)
4. Section 4: Sarcasm Detection (2–3 pages maximum — background only)
5. Section 6: Low-Resource NLP (2–3 pages maximum — justification only)
6. Section 8: Critical Synthesis (2–3 pages maximum — no re-narration)
7. Section 10: Conclusion (1–2 pages)

### Suggested Revision Order

| Revision Pass | Focus |
|---|---|
| Pass 1 | Internal coherence of each section: does every paragraph contribute to the section's stated purpose? |
| Pass 2 | Transitions: does every section end and begin with an explicit connection? |
| Pass 3 | Synthesis quality: identify any paragraph that describes a single paper and restructure it thematically |
| Pass 4 | Gap traceability: for each gap in Section 9, trace backwards through the review to confirm it is supported |
| Pass 5 | Scope compliance: remove any content that falls outside the scope defined in Section 3 |
| Pass 6 | Citation density: ensure no major claim has fewer than 2 citations |
| Pass 7 | Final language and formatting pass |

### Final Checklist Before Submission

**Structure**
- [ ] All 10 sections present with complete subsections
- [ ] PRISMA flow diagram included
- [ ] All recommended figures and tables present

**Scope**
- [ ] No discussion of Sinhala OCR, ASR, MT, chatbots, QA, or summarisation
- [ ] Every paper reviewed is relevant to sarcasm-aware SA or its direct prerequisites

**Synthesis**
- [ ] Section 8 makes comparative claims across multiple studies (not paper summaries)
- [ ] Contradictions in the literature are explicitly addressed
- [ ] Every major synthesis claim cites 2+ papers

**Research Gaps**
- [ ] Each gap in Section 9 is traceable to Section 8 evidence
- [ ] Gaps are categorised (methodological, resource, linguistic, evaluative)
- [ ] Proposed research is explicitly connected to each identified gap

**Writing Quality**
- [ ] Every section has an explicit transition sentence to the next section
- [ ] No single paper is described in isolation across more than one paragraph
- [ ] Technical terms are defined on first use and not re-explained repeatedly

**Compliance**
- [ ] Review methodology is documented and reproducible
- [ ] Author guidelines of the target journal are met (word count, reference format, section requirements)
- [ ] Limitations of the review are acknowledged in Section 10

---

## 13. Evidence and Citation Protocol (Execution Mode)

> This section governs **how** any section of the SLR is actually written once drafting begins — i.e., the rules to follow when producing real chapter text from real uploaded papers. Sections 1–12 govern structure and content; this section governs evidentiary discipline and citation behaviour. Both must be followed together.

### 13.1 Evidence Constraint (Strict)

- Use **only** the uploaded/provided papers as evidentiary basis. Do not draw on outside knowledge, memory of other literature, or assumed facts.
- Do not invent citations, results, datasets, or limitations that are not explicitly present in the source papers.
- If a claim the blueprint calls for (e.g., a gap, a comparison, a benchmark figure) is not supported by the available papers, do not approximate it. State explicitly:
  > *"No sufficient evidence found in the uploaded literature."*
- This applies to every section, but is most critical in Section 5 (Sarcasm-Aware SA), Section 7 (Sinhala NLP), Section 8 (Critical Synthesis), and Section 9 (Research Gap Analysis), where ungrounded claims most damage credibility.

### 13.2 Claim-Level Citation Rule (Anti-Overcitation)

Citations are attached to **claims**, not sentences. A claim is a unit of synthesized meaning — it may span 2–5 sentences or a full paragraph.

**Do not:**
- Cite every sentence individually
- Repeat the same citation across consecutive sentences
- Attach citations to transition or narrative sentences
- Attach citations to general/obvious statements

**Do:**
- Group citations behind the claim they jointly support: `[A, B, C]`
- Let one citation (or grouped citation) carry an entire synthesized idea
- Reserve citation density for places where Section 10 ("Supporting Arguments with Evidence") already requires 2–3 converging sources — that is claim-level, not sentence-level, density

**Example:**

✅ *Correct:*
> Transformer-based models outperform traditional approaches in sarcasm detection tasks due to their ability to capture contextual dependencies across tokens [A, B, C].

❌ *Incorrect:*
> Transformer-based models outperform traditional approaches [A]. They capture contextual dependencies [B]. This improves accuracy [C].

### 13.3 When Citations ARE Required

Cite only when:
- Reporting a specific finding from a paper
- Describing a dataset, model, or method
- Reporting experimental results or metrics
- Comparing specific studies directly
- Stating a limitation explicitly drawn from a paper

### 13.4 When Citations Are NOT Required

Do not cite for:
- General academic transitions (the Section 10 "Maintaining Logical Flow" sentences)
- Narrative/connective sentences
- Synthesis statements that summarise a paragraph's already-cited evidence
- Obvious domain knowledge (e.g., "sentiment analysis is widely used in opinion mining")
- Interpretive conclusions drawn within a paragraph that has already cited its evidence

**Allowed unsourced synthesis statements** (only if the paragraph has already cited supporting evidence earlier):
- "Overall, transformer-based models dominate recent approaches."
- "A consistent trend toward context-aware modeling is observed."
- "Performance remains limited in low-resource settings."
- "These findings suggest a clear research gap."

### 13.5 Paragraph-Level Synthesis Rule

Every paragraph must function as a coherent analytical unit, not a chain of cited sentences. A paragraph should:
- Integrate findings from multiple studies
- Compare studies against each other
- Surface a trend, pattern, or contradiction
- Conclude with a synthesized interpretation
- Use the minimum citation density needed to support its claims

**Self-check before finalizing a paragraph:** Could you delete any single citation and still have the paragraph make sense as a synthesized argument? If removing one citation collapses the paragraph into an unsupported claim, the paragraph is too thin on evidence. If the paragraph reads as a list of "Paper X says... Paper Y says..." even with grouped citations, it has not been synthesized — rewrite it per Section 6 (Critical Synthesis Strategy).

### 13.6 Relationship to Section 10 and Section 11 of This Blueprint

This protocol does not relax the evidentiary standards already set in Section 10 ("Supporting Arguments with Evidence": every limitation/gap claim needs 2–3 papers) or Section 11 (avoid unsupported claims). It specifies the *citation mechanics* for meeting those standards without overcitation. Over-citation (sentence-level tagging) is treated as a **formatting error** with the same severity as under-citation (unsupported claims).

---

## 14. Required Output Format for Every Section

When a chapter/section of the SLR is actually drafted from the uploaded papers, it must be delivered in three parts, in this order:

### Part A — Final SLR Content
The actual chapter/section text, written according to the structural and depth requirements defined for that section in Section 4 (Detailed Section Breakdown), following the citation protocol in Section 13.

### Part B — Sentence-Level Evidence Traceability Table

Provide a traceability table for **every sentence** in the generated SLR section.

Each sentence must have at least one supporting source. If a sentence synthesizes information from multiple papers, include all relevant supporting papers.

| Field                          | Description                                                                                                                                               |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sentence ID                    | S1, S2, S3...                                                                                                                                             |
| SLR Sentence                   | The exact sentence as written in the SLR                                                                                                                  |
| Supporting Paper(s)            | Author, Year                                                                                                                                              |
| Evidence Location              | Section / Subsection / Page number (if available)                                                                                                         |
| Supporting Evidence (Verbatim) | The exact supporting text copied from the source paper. If multiple papers support the sentence, provide the relevant excerpt from each paper separately. |
| Support Type                   | Direct Support / Partial Support / Synthesized from Multiple Papers                                                                                       |
| Confidence                     | High / Medium / Low                                                                                                                                       |

### Deep Reading Requirement (v1.4) — Read Results, Not Just Abstracts

> **Problem observed:** Evidence in the traceability table has been drawn predominantly from pages 1–2 of uploaded papers (abstract and introduction). This means the most valuable content — experimental results, performance tables, dataset statistics, ablation studies, limitations sections, and conclusions — is being ignored. An SLR built from abstracts alone is not a systematic review.

**Before drafting any SLR sentence that cites a paper, the following sections of that paper MUST be read:**

| Paper Section | What to Extract for the SLR |
|---|---|
| Abstract | Orientation only — never the sole evidence source for any SLR sentence |
| Introduction | Problem framing, motivation — not findings |
| **Related Work / Background** | What prior work the authors identify; gaps they acknowledge |
| **Methodology / Model** | Specific architectural choices, dataset details, training setup |
| **Results / Experiments** | ⭐ PRIMARY SOURCE — accuracy, F1, Macro-F1, dataset sizes, ablation results, comparison tables |
| **Discussion** | ⭐ PRIMARY SOURCE — author interpretation of why results are strong or weak |
| **Conclusion / Limitations** | ⭐ PRIMARY SOURCE — author-stated limitations, future directions, explicit gap statements |
| **Tables and Figures** | ⭐ PRIMARY SOURCE — numerical results are primary evidence for any performance claim |

**Hard rule:** If the only evidence available for a sentence comes from the abstract or introduction of the cited paper, that traceability entry must be flagged as `Partial Support — abstract/intro only`. The Results, Discussion, and Conclusion sections must be consulted before the entry can be marked `Direct Support`.

**Why this matters for the SLR:** The SLR's analytical value comes from reporting what studies found, achieved, and failed to solve — not what they claimed they would do. Abstracts report goals and claimed highlights. Results tables report conditions, baselines, and actual numbers. Discussion sections contain the nuances that distinguish one study's contribution from another's. Limitation sections contain the gap evidence that Section 9 of the SLR depends on. None of this is on page 1 or 2.

* Every sentence must be traceable to one or more uploaded papers.
* Copy the **supporting evidence exactly as it appears in the source paper**. Do **not** paraphrase or rewrite the supporting evidence.
* If multiple excerpts are needed to support a synthesized sentence, include each excerpt separately and clearly identify its corresponding paper.
* Do not fabricate, modify, or shorten quotations in a way that changes their meaning.
* If an exact supporting passage cannot be located, do **not** claim direct support. Instead, mark the sentence as **Partial Support** or **Unsupported**, explain why, and recommend revising or removing the sentence.
* If page numbers or section headings are unavailable, provide the most precise location that can be identified.

### Evidence Relevance Rule (v1.3 — Anti-Unrelated-Evidence)

> **Problem observed:** Supporting evidence entries in the traceability table have included passages from source papers that are topically adjacent but do not directly support the specific claim made in the SLR sentence. This is a form of evidence mismatch that undermines the table's audit function.

**The supporting evidence excerpt must satisfy ALL three of the following conditions:**

1. **Topical match:** The excerpt must discuss the same specific phenomenon, method, dataset, or finding as the SLR sentence — not a related topic in the same paper.
2. **Directional match:** The excerpt must support the same conclusion or direction as the SLR sentence. An excerpt that discusses a limitation cannot support a claim about performance, even if both appear in the same paper.
3. **Specificity match:** If the SLR sentence makes a specific claim (e.g., a percentage, a model name, a language), the excerpt must contain or directly imply that specific claim — not merely be from a section of the paper that is broadly relevant.

**If any condition is not met, the evidence entry must be marked as:**
- `Partial Support` — if the excerpt is related but does not directly satisfy all three conditions; explain what is missing
- `Unsupported` — if no passage in the paper directly satisfies the conditions; recommend revising or removing the SLR sentence

**Common unrelated-evidence patterns to reject:**

| SLR Sentence Claim | Unrelated Evidence (Reject) | Reason |
|---|---|---|
| "XLM-R achieves 88.4% on Sinhala SA" | General passage about XLM-R's multilingual training | Does not contain the Sinhala-specific result |
| "Sarcasm annotation has low IAA" | Passage about sentiment annotation difficulty | Wrong task — sentiment ≠ sarcasm |
| "Translation destroys sarcasm signals" | Passage about MT quality for formal text | Domain mismatch — formal text ≠ sarcasm |
| "No Sinhala sarcasm corpus exists" | Passage listing Sinhala NLP tasks broadly | Does not specifically confirm absence of sarcasm corpus |

**The traceability table exists to catch mismatched evidence — not to document that a paper was read. Every entry must be genuinely direct.**


### Part C — Hallucination Audit
A short audit checking the drafted section for:
- Unsupported statements
- Weakly supported claims
- Overgeneralizations without evidence
- Missing citations where Section 13.3 requires one

If the section is clean, state:
> *"No unsupported claims detected based on the uploaded sources."*

If issues are found, list them explicitly with the Claim ID affected and the specific problem (e.g., "C4 generalizes a single-study finding as a field-wide trend").

### Applying This to Section 10 (Conclusion)

Section 10 (Conclusion) of the SLR structure (see Section 4 above) is the most likely section to be drafted using this three-part output format, since it requires synthesis across the entire review without introducing new literature. When drafting Section 10:
- Part A should synthesize findings, trends, limitations, and the research gap into a closing argument — strictly using minimal, claim-level citations
- Part B should trace only the conclusion's major claims (typically 5–10 Claim IDs), not every sentence
- Part C should confirm no new, uncited material was introduced relative to Sections 3–9

---

---

## 15. Citation Discipline, Findings-Oriented Writing, and Synthesis Quality

> **NEW SECTION — added to address a recurring execution problem:** when writing chapters using this blueprint, output tends to become over-cited, reads like a general NLP textbook, and loses focus on what the PRISMA-selected studies actually found, compared, achieved, and failed to solve. This section provides targeted rules to correct that pattern. It works in conjunction with Section 13 (citation mechanics) and Section 6 (synthesis strategy) — all three must be applied together.

---

### 15.1 Citation Discipline: Rules for What Gets Cited and How

#### The Core Principle

Citations exist to attribute **specific, non-obvious claims** to their source. They do not exist to signal thoroughness, demonstrate reading, or legitimize every sentence. Over-citation is treated as a writing quality problem with the same severity as under-citation.

#### Rule 1: Never Cite Common Knowledge or Established Definitions

The following categories require **no citation**, even if a paper happens to mention them:

| Content Type | Example | Citation Needed? |
|---|---|---|
| Standard task definitions | "Sentiment analysis classifies text polarity as positive, negative, or neutral." | ✗ No |
| Widely known model names | "BERT uses bidirectional self-attention." | ✗ No |
| Obvious limitations of old methods | "Lexicon-based approaches are context-blind." | ✗ No (unless reporting a measured result) |
| General field trends | "Transformer models have become dominant in NLP." | ✗ No |
| Logical deductions within a paragraph | "This suggests that sarcasm cannot be resolved by surface polarity alone." | ✗ No (if earlier sentences already cited support) |
| Section-closing synthesis sentences | "Across the reviewed studies, joint models consistently outperform pipeline approaches." | ✗ No (if the paragraph supporting this is already cited) |

**Why this matters:** Attaching citations to every sentence turns the SLR into a citation chain rather than a scholarly argument. It also signals to reviewers that the author cannot distinguish between knowledge and attribution.

---

#### Rule 2: Apply Citations at the Claim Level, Not the Sentence Level

A **claim** is a discrete unit of argued meaning, which may span several sentences. One grouped citation supports the entire claim — not each sentence within it.

**❌ Sentence-level (incorrect):**
> Transformer-based models outperform classical ML for sarcasm detection [A]. They capture contextual dependencies [B]. This enables better handling of implicit irony [C]. Several studies confirm this on benchmark datasets [D].

**✅ Claim-level (correct):**
> Transformer-based models consistently outperform classical ML approaches for sarcasm detection, primarily because their contextual representations capture the implicit, cross-sentence dependencies that feature-based classifiers cannot encode [A, B, C].

The second version is analytically stronger, more readable, and correctly attributes the claim to a cluster of supporting studies without cluttering individual sentences.

---

#### Rule 3: Use Grouped Citations for Multi-Study Findings

When multiple PRISMA-selected papers support the same finding, group them behind the claim: `[A, B, C]`. Do not write a separate sentence for each paper.

**What grouped citations should look like:**

> Incongruity-aware architectures have consistently outperformed standard attention models across English sarcasm benchmarks, with reported F1 gains ranging from 3–8% [He et al., 2023; Hao et al., 2023; Qin et al., 2025].

This is one citation cluster supporting one synthesized finding. It is not three separate observations.

**When to use individual citations:**

Use a single, named citation only when attributing a result or claim that belongs specifically and exclusively to one study — for example, a dataset size, a specific accuracy figure, or a unique architectural decision reported by exactly one paper.

---

#### Rule 4: Know When Citations ARE Required

Always cite when:

- Reporting a **specific numerical result** (accuracy, F1, dataset size) from a paper
- Naming a **specific dataset** introduced or used by a study
- Describing an **architectural decision or method** that is specific to a paper
- Stating a **limitation explicitly acknowledged** by the authors of a study
- Making a **comparative claim** between two specific studies (cite both)
- Claiming something is the **first**, **best**, or **most recent** — all verifiable assertions require attribution
- Stating that **no prior work exists** on a topic (cite the source that establishes this absence, e.g., a survey paper)

---

#### Rule 5: Do Not Cite for Transitions, Context, or Rhetoric

The following sentence types should never carry citations:

- Transition sentences between paragraphs or sections
- Motivational or framing sentences that set up an argument
- Synthesis conclusions that summarize evidence already cited earlier in the paragraph
- Statements of analytical interpretation ("This reveals a gap in...")
- Sentences that restate a finding already cited one or two sentences earlier

---

### 15.2 Findings-Oriented Writing: What the SLR Exists to Report

#### The Core Principle

Every paragraph of the SLR should answer one or more of the following questions about the PRISMA-selected studies:

- **What did researchers find?** (results, performance, trends)
- **What did they compare?** (methods, datasets, architectures, languages)
- **What did they achieve?** (benchmarks, improvements, new resources)
- **What did they fail to solve?** (explicitly stated limitations, unresolved challenges)
- **Where do they disagree?** (contradictions, inconsistencies across studies)

If a paragraph cannot be traced to at least one of these questions, it is descriptive filler — cut it or rewrite it as an analytical statement.

---

#### Rule 6: Prioritize What Researchers Found Over What Concepts Mean

The SLR is not a textbook. It does not explain what attention mechanisms are, how BERT was trained, or what "low-resource" means in theory. It reports what the reviewed studies found when they used these techniques.

**❌ Textbook-style (incorrect for an SLR):**
> Transformer models use self-attention to weigh each token relative to all others in a sequence. This enables bidirectional contextual understanding, which is particularly useful for capturing long-range dependencies in sentiment analysis tasks.

**✅ Findings-oriented (correct):**
> Among the reviewed studies, transformer-based models demonstrated substantially higher sarcasm detection accuracy than RNN and LSTM baselines — a consistent finding across three benchmarks [A, B, C] — attributed primarily to their capacity for cross-sentence incongruity modeling rather than local sequential pattern matching.

The second version tells the reader what the selected literature discovered. The first tells the reader what an NLP textbook would say.

---

#### Rule 7: Report Achievements with Specificity

When reporting what studies achieved, be precise about the condition under which the result was obtained. Vague achievement claims ("BERT performs well on sarcasm") have no analytical value in an SLR.

| Vague | Specific |
|---|---|
| "XLM-R performs well for Sinhala." | "XLM-R-large achieved 88.4% accuracy on code-mixed Sinhala sentiment, the highest reported result across all reviewed Sinhala SA studies [ref]." |
| "Sarcasm detection is difficult." | "Across the reviewed studies, implicit sarcasm — where no surface polarity mismatch is present — remained the dominant failure mode, with F1 scores dropping by 10–18% compared to explicit sarcasm [A, B]." |
| "Context helps sarcasm detection." | "Models incorporating conversational context (prior utterance history) consistently outperformed single-sentence classifiers in sarcasm detection [A, B, C], though performance gains diminished when context windows exceeded three prior turns." |

---

#### Rule 8: Report Limitations as Findings, Not as Caveats

Limitations documented by study authors are primary findings of the SLR — not footnotes or hedges. When a study explicitly acknowledges a limitation, report it as an analytical result:

**❌ Caveat style:**
> The model achieved 91% F1, although it was only tested on English.

**✅ Findings style:**
> The model achieved 91% F1 on English sarcasm datasets; the authors explicitly noted that no multilingual or cross-lingual evaluation was conducted [ref], leaving generalizability to low-resource languages undemonstrated.

The second version frames the limitation as part of the evidentiary record, which is what makes it useful for Section 9 (Research Gap Analysis).

---

#### Rule 9: Surface Trends, Disagreements, and Unresolved Challenges

The SLR adds value beyond any individual paper by identifying patterns that only become visible when multiple studies are read together. Each thematic subsection should contain at least one of the following analytical moves:

**Trend identification:**
> Across the reviewed studies, the field shows a clear shift from explicit sarcasm markers (hashtags, punctuation patterns) toward implicit incongruity modeling, with the most recent transformer-based papers almost exclusively targeting the latter.

**Disagreement reporting:**
> Two reviewed studies report contradictory findings on the utility of user history for sarcasm detection: [A] found significant accuracy gains from author-level context, while [B] found no improvement — a discrepancy attributable to the former's use of long-form Reddit threads versus the latter's Twitter test set, where user history is sparse.

**Unresolved challenge framing:**
> Despite consistent performance improvements from context-aware models, no reviewed study resolved the implicit sarcasm problem for non-English text. The limitation appears in all reviewed low-resource language studies as a future direction, confirming it as a structural gap rather than a dataset-specific artifact.

---

#### Rule 10: Exclude Generic NLP Background That Does Not Serve the Research Questions

Before including any explanatory or background content, apply this test:

> *"Does this explanation directly help the reader understand a finding, gap, limitation, or comparison in the selected studies — specifically within the scope of sarcasm-aware sentiment analysis for Sinhala?"*

If the answer is no, exclude it.

**Content that typically fails this test and should be cut:**

- General explanations of how RNNs or CNNs work
- Descriptions of how transformers were pre-trained on large corpora
- Broad definitions of NLP tasks not directly reviewed (NER, QA, MT, summarization)
- Historical narrative about NLP's development as a field
- Conceptual definitions of low-resource languages beyond what is necessary to establish the Sinhala context
- Re-explanations of the same concept across multiple sections (define once; do not repeat)

**Content that passes the test and should be included:**

- Why a specific architectural choice made by reviewed studies matters for sarcasm or Sinhala (not how it works in general)
- How a methodological limitation explicitly reported by an author constrains the applicability of their results
- Why a specific evaluation metric was inadequate for a task as reported in the reviewed literature

---

### 15.3 Synthesis Quality: Rules for Paragraphs That Argue, Not List

#### The Core Principle

A paragraph in an SLR is a unit of argument, not a unit of storage. It should make a claim, support it with evidence from multiple studies, and draw an analytical conclusion. A paragraph that could be replaced by a bulleted list of paper summaries has not been synthesized.

---

#### Rule 11: Every Paragraph Must Integrate Multiple Studies

A paragraph that discusses only one study is a paper summary. An SLR paragraph integrates findings from two or more studies in service of a single analytical point.

**The minimum structure of a synthesized paragraph:**

1. **Opening claim sentence** — the synthesis point the paragraph will demonstrate
2. **Multi-study evidence** — 2–4 studies cited together or in contrast, with specific findings
3. **Analytical interpretation** — what the combined evidence means (trend, limitation, contradiction)
4. **Bridge** (optional) — connection to the next paragraph or section

**Self-check:** If every sentence in a paragraph has its own citation, the paragraph is a list of paper summaries wearing synthesis clothing. Rewrite it: lead with the analytical point, then bring in the evidence.

---

#### Rule 12: Organize Around Themes and Research Questions, Not Papers

The SLR's thematic structure (defined in Section 5) exists precisely to prevent paper-by-paper organization. Within each thematic subsection, the organizing principle is the **research question the theme addresses**, not the papers that happen to address it.

**❌ Paper-organized (incorrect):**
> Joshi et al. [2015] proposed an incongruity-based model for sarcasm detection. He et al. [2023] developed an adaptive incongruity extraction network. Qin et al. [2025] introduced a GGNN-based approach with affective dependency graphs.

**✅ Theme-organized (correct):**
> Incongruity modeling has emerged as the dominant paradigm in sarcasm detection, operationalized through progressively more sophisticated architectures: from rule-based sentiment-context mismatch detection [Joshi et al., 2015] to cross-attention over commonsense knowledge [He et al., 2023] to graph neural networks encoding affective polarity shifts at the dependency level [Qin et al., 2025]. This progression reflects a shared theoretical grounding in the insight that sarcasm is structurally defined by the gap between surface expression and situational expectation.

The second version tells you something. The first version lists things.

---

#### Rule 13: Use Contrast and Contradiction as Analytical Tools

Contradictory findings across studies are not problems to smooth over — they are analytical opportunities. When two reviewed studies reach different conclusions about the same phenomenon, the SLR's job is to explain why, using differences in dataset, evaluation metric, language, domain, or method as explanatory variables.

**Formula for handling contradictions:**

> [Study A] found [X] under [conditions A]. [Study B], however, found [not-X] under [conditions B]. This discrepancy is likely attributable to [explanatory variable], which suggests that [analytical conclusion with implications for the research problem].

This structure converts a contradiction from a liability into evidence — specifically, evidence about the boundary conditions of a finding.

---

#### Rule 14: Distinguish Between What the Literature Establishes and What It Leaves Open

Every thematic subsection should close by explicitly distinguishing two things:

1. **What the reviewed literature has established** — findings supported by multiple converging studies
2. **What the reviewed literature has left open** — findings from only one study, inconsistent findings, or explicit future directions

This distinction is the direct precursor to the gap analysis in Section 9. If it is not made systematically in Sections 3–7, Section 9 will be forced to assert gaps without evidential grounding.

**Template sentence for closing a subsection:**

> While [X] is well-established across multiple reviewed studies [citations], [Y] remains unresolved: only [one study / no reviewed study] addresses [specific issue], and [contradictory findings / absence of evidence] prevents a firm conclusion at this stage.

---

#### Rule 15: The Section 8 (Critical Synthesis) Standard

Section 8 is the highest-stakes section for synthesis quality. The following requirements apply specifically to it, in addition to all rules above:

- Every comparative claim must reference at least **two studies on each side** of the comparison
- At least **one explicit contradiction** must be identified and explained per subsection
- Every subsection must close with a **synthesis conclusion sentence** that is not supported by a new citation (it is a conclusion drawn from already-cited evidence within that subsection)
- The section as a whole must produce at least **four distinct analytical observations** that did not appear explicitly in any individual reviewed paper — these emergent insights are the primary contribution of Section 8

If Section 8 could be produced by reading each paper individually and summarizing it, it has not been synthesized. Its content should only be possible to write after reading all the papers together.

---

### 15.4 Diagnostic Checklist: Catching Over-Citation and Under-Synthesis Before Revision

Apply this checklist to any drafted section before revision:

**Citation Discipline**
- [ ] No sentence-level citation chains exist (consecutive sentences each with their own citation)
- [ ] No citation appears on a definition, transition, or synthesis-conclusion sentence
- [ ] No common-knowledge claim is cited
- [ ] Grouped citations `[A, B, C]` are used wherever multiple studies support a single finding
- [ ] Each citation block can be justified by Rule 3 or Rule 4 above

**Findings Orientation**
- [ ] Every paragraph answers at least one of: what did researchers find / compare / achieve / fail to solve?
- [ ] No paragraph could be replaced by a textbook definition without losing analytical content
- [ ] All reported results include the condition under which they were obtained (dataset, language, metric)
- [ ] Author-stated limitations are reported as findings, not caveats
- [ ] At least one trend, disagreement, or unresolved challenge is identified per subsection

**Synthesis Quality**
- [ ] No paragraph discusses only one study
- [ ] Section organization follows themes and research questions, not paper order
- [ ] At least one contradiction across studies is explicitly addressed and explained
- [ ] Each subsection closes by distinguishing established findings from open questions
- [ ] Section 8 contains at least four emergent analytical observations not present in any single reviewed paper

---

---

## 16. Findings Extraction Protocol and Overcitation Hard Rules

> **NEW — v1.4.** This section addresses two execution-level failures observed across drafted chapters: (1) specific research findings — accuracy figures, F1 scores, dataset statistics, model comparisons, and author-stated limitations — are not being reported in the SLR content despite being available in the uploaded papers; and (2) overcitation continues to occur at the sentence level even after earlier guidance. This section provides hard, operational rules for both problems.

---

### 16.1 Mandatory Findings Reporting

The SLR must contain specific numerical and empirical findings from the reviewed studies. These are not optional enrichments — they are the primary evidence that makes the SLR analytical rather than descriptive.

#### What counts as a reportable finding

Every study in the PRISMA selection that reports any of the following must have that information represented in the SLR text:

| Finding Type | Examples | Where It Belongs in the SLR |
|---|---|---|
| Classification accuracy | "XLM-R achieved 88.4% accuracy on Sinhala code-mixed SA" | Section 7.2 or 8 |
| F1 / Macro-F1 score | "Macro-F1 of 62.04% on the 19,875-post news comment dataset" | Section 7.2 or 8 |
| Dataset statistics | "SOLD: 10,000 manually annotated Twitter posts" | Section 7.3 |
| Model comparison result | "XLM-R-large outperformed XLM-R-base by 2.88 Macro-F1 points" | Section 7.2 or 8 |
| Ablation finding | "Removing the incongruity layer dropped F1 by 7.2%" | Section 5 or 8 |
| Author-stated limitation | "Authors note the model was not tested on informal social media text" | Section 7.2, 7.5, or 9 |
| Explicit future direction | "Authors identify sarcasm detection as a critical unresolved challenge" | Section 7.6 or 9 |
| IAA / annotation quality | "Krippendorff's Alpha of 0.81 achieved after adjudication" | Section 7.3 |
| Performance degradation | "VADER drops from 97.1% to 22.9% accuracy under sarcastic framing" | Section 3.5 or 5.1 |
| Zero-shot vs. fine-tuned gap | "Few-shot with 100 examples substantially outperformed zero-shot" | Section 6 |

#### Hard rule: no section may report only method descriptions

If a section discusses a study but reports only *what the study did* (the method, the architecture, the dataset used) without reporting *what the study found* (the result, the limitation, the conclusion), the section is incomplete. Every study description must include at least one finding.

**❌ Method-only (incomplete):**
> Bandaranayake and Usoof [2025] conducted a systematic comparison of transformer models on a Sinhala news comment dataset using XLM-R-large and XLM-R-base architectures.

**✅ Method + finding (complete):**
> Bandaranayake and Usoof [2025] systematically compared transformer models on a 19,875-post Sinhala news comment dataset, with XLM-R-large achieving the best Macro-F1 of 62.04%, outperforming XLM-R-base at 59.16%. Critically, both models were trained and evaluated exclusively on formal news comments — a domain where sarcasm is rare — and the authors explicitly noted broader informal social media data as a needed future direction.

The second version reports the method *and* the specific result *and* the author-stated limitation. All three components are required.

---

### 16.2 Where Findings Must Appear in Each Section

Each SLR section has a different findings priority. The table below specifies what types of findings are mandatory per section:

| SLR Section | Mandatory Finding Types |
|---|---|
| Section 3 (SA Foundations) | Performance collapse on sarcasm (e.g., VADER 97.1% → 22.9%); limitation of each paradigm stated with evidence |
| Section 4 (Sarcasm Detection) | Best reported detection accuracy per paradigm; IAA scores for sarcasm annotation; explicit limitations per approach |
| Section 5 (Sarcasm-Aware SA) | Best reported metrics per integration approach (pipeline / joint / end-to-end); dataset sizes; dataset-method coupling problem with specific examples |
| Section 6 (Low-Resource NLP) | Zero-shot vs. few-shot performance gap with numbers; XLM-R gains over mBERT (e.g., 14.6% on XNLI); morphological complexity impact with evidence |
| **Section 7 (Sinhala NLP)** | ⭐ All Sinhala-specific accuracy and F1 figures; all dataset sizes and domains; all author-stated limitations; all explicit future directions; IAA scores for Sinhala annotation work |
| Section 8 (Critical Synthesis) | Cross-study performance comparisons with numbers; metric inconsistency examples; the Sinhala-specific performance ceiling with cited figures |
| Section 9 (Gap Analysis) | Gap claims must cite specific findings from Sections 3–8 — not general observations |

---

### 16.3 Overcitation Hard Rules (Sentence-Type Blocklist)

The following sentence types **must never carry a citation**, without exception. If a citation appears on any of these sentence types, remove it:

| Sentence Type | Example | Citation? |
|---|---|---|
| Section-opening context sentence | "Sentiment analysis has evolved significantly over the past two decades." | ✗ Never |
| Transition sentence between paragraphs | "Building on this understanding, the following section examines sarcasm detection." | ✗ Never |
| Synthesis-conclusion sentence at end of paragraph | "Together, these findings suggest that transformer-based approaches consistently outperform earlier paradigms." | ✗ Never — the paragraph's earlier citations carry this |
| Definition of a well-known concept | "BERT is a bidirectional transformer pre-trained on large text corpora." | ✗ Never |
| Restatement of the research problem | "Sarcasm remains a major challenge for existing Sinhala sentiment analysis systems." | ✗ Never (unless first introduction of a specific statistic) |
| Sentence that rephrases the previous cited sentence | Any sentence that says essentially the same thing as the sentence above it | ✗ Never |

#### The one-citation-per-claim rule

A **claim** is a discrete analytical point. It may be expressed in one sentence or several sentences — but it is one idea. One grouped citation supports the entire claim. Do not re-cite inside a claim.

**What a claim looks like across multiple sentences:**

> Incongruity-aware models represent the current state of the art in sarcasm detection. These architectures explicitly encode the mismatch between a text's surface sentiment and its situational context, assigning higher attention weights to tokens with opposing polarities. Across three English benchmarks, this approach has consistently outperformed standard transformer fine-tuning by 3–8 F1 points [He et al., 2023; Hao et al., 2023; Qin et al., 2025].

Three sentences, one citation cluster at the end. **Not** a citation on each sentence. The claim is the whole paragraph — the citation cluster supports the whole paragraph.

#### Citation density self-check before submitting any drafted section

Count the citations in every paragraph. Then apply this test:

- **More citations than sentences** → severe overcitation; rewrite the paragraph as a claim-level synthesis
- **A citation on every sentence** → sentence-level overcitation; consolidate into grouped claims
- **Citations on transition, definition, or conclusion sentences** → remove those citations immediately
- **Same citation appearing on two consecutive sentences** → collapse into one sentence or move citation to the end of the claim
- **A paragraph with zero citations** → check whether it contains any finding or specific claim; if yes, add a citation; if it is pure synthesis-conclusion, no citation needed

---

### 16.4 The Findings-First Paragraph Template

Every paragraph in Sections 3–8 should be written in this order:

```
1. CLAIM SENTENCE (no citation)
   State the analytical point the paragraph will demonstrate.

2. EVIDENCE SENTENCES (with grouped citation at end of block)
   Report specific findings: accuracy figures, F1 scores, dataset sizes,
   model comparisons, author-stated limitations. 2–4 sentences.
   [Citation cluster here]

3. ANALYTICAL INTERPRETATION (no citation)
   What do these findings mean together? What trend, limitation,
   or contradiction do they reveal?

4. BRIDGE SENTENCE (no citation — optional)
   Connect to the next paragraph or subsection.
```

**Applying this template to Section 7 (highest priority):**

> [CLAIM] Transformer-based models have established the current performance ceiling for Sinhala sentiment analysis, though this ceiling reflects significant constraints in training data domain and sarcasm coverage.
>
> [EVIDENCE] Senevirathna et al. [2025] achieved 88.4% accuracy using a hybrid XLM-RoBERTa architecture integrated with domain-specific lexicon correction on Sinhala and code-mixed content. On a larger 19,875-post news comment dataset, Bandaranayake and Usoof [2025] reported a best Macro-F1 of 62.04% with XLM-R-large, outperforming XLM-R-base at 59.16%. Both studies trained exclusively on formal news-domain data and neither addressed sarcasm as a classification challenge; the former explicitly identified broader informal social media data as a necessary future direction.
>
> [INTERPRETATION] The gap between the 88.4% accuracy figure and the 62.04% Macro-F1 on the larger dataset reflects the well-documented difficulty of multi-class Sinhala sentiment classification at scale, and both figures were achieved under conditions — formal text, no sarcasm — that do not represent the informal, irony-laden social media discourse that defines real Sri Lankan digital communication.
>
> [BRIDGE] This formal-domain ceiling becomes particularly significant when considered against the characteristics of Sinhala social media language, examined in the following subsection.

This paragraph reports specific numbers, attributes them to specific studies, draws an analytical conclusion, and moves forward. It has exactly two citations — one grouped cluster for the evidence block.

---

### 16.5 Quick-Reference: What the SLR Must and Must Not Do

| Must DO | Must NOT DO |
|---|---|
| Report specific accuracy, F1, dataset size from every reviewed study | Describe what a study set out to do without reporting what it found |
| Extract findings from Results, Discussion, Conclusion, and Tables sections | Cite only the abstract or introduction of a paper |
| Use grouped citations at the end of a claim block | Attach a citation to every sentence |
| Include author-stated limitations as primary findings | Treat limitations as footnotes or afterthoughts |
| Report the condition under which every result was obtained | Report a percentage without naming the dataset, metric, and language |
| Flag any SLR sentence whose only evidence is from page 1–2 of a paper | Accept abstract-only evidence as Direct Support |
| Let synthesis-conclusion sentences stand without citations | Add a citation to a synthesis sentence "for safety" |

*Blueprint version 1.4 | Version 1.4 adds Section 16 (Findings Extraction Protocol and Overcitation Hard Rules) and patches Section 14 Part B with the Deep Reading Requirement. These address two observed execution failures: specific research findings not being reported in SLR content, and evidence being drawn from paper abstracts/introductions rather than results and conclusion sections. All prior sections unchanged.*
