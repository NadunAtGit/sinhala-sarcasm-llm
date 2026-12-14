# Detect, then reason? Hybrid encoder–LLM routing for sarcasm-aware sentiment in Sinhala and Singlish

Code, prompts, frozen configurations and model outputs for the study.
The design freeze is tagged `v1.0-frozen`.

- **Data:** see [`data_release/`](data_release/README.md). No comment text is included; comment texts are available under restricted access.
- **History note:** on 14 December 2026 the git history was rewritten to remove comment text, notebook outputs and review files. Commit dates and order are unchanged, but commit hashes changed: hashes quoted inside `FROZEN.json`, `RESEARCH_LOG.md` and the addenda refer to the original history. The freeze commit is marked by the tag `v1.0-frozen`.
- **Licences:** code under MIT (`LICENSE`); data in `data_release/` under CC BY 4.0.

\### Research Questions



To address the detection–resolution gap and fulfill the research aim of resolving the intended sentiment of sarcastic comments in Sinhala and Singlish social media using LLM reasoning alone or on top of an encoder's sarcasm decision, this study is guided by four primary research questions:



\*\*RQ1.\*\* How does a retrieval-augmented LLM reasoning framework compare with fine-tuned XLM-RoBERTa in detecting sarcasm and in classifying the intended sentiment of Sinhala and Singlish social-media comments?



\*\*RQ2.\*\* Does a hybrid framework, in which a fine-tuned XLM-RoBERTa model detects sarcasm and an LLM reasoning layer resolves the intended sentiment of comments flagged as sarcastic, reduce the sarcasm penalty relative to the encoder alone?



\*\*RQ3.\*\* Which elements (retrieved annotated examples, multi-agent reasoning decomposition, the encoder's sarcasm decision, and gold sarcasm information) account for any improvement, and does an LLM make more use of sarcasm information than the encoder does?



\*\*RQ4.\*\* Does LLM reasoning reduce the Negative over-prediction error on sarcastic comments whose intended sentiment is Neutral or Positive, and how do the remaining errors vary by script (Sinhala, Singlish, mixed)?



Specifically, RQ1 evaluates the standalone LLM reasoning framework, RQ2 assesses the hybrid encoder–LLM architecture, RQ3 isolates individual reasoning components and oracle controls, and RQ4 investigates the mitigation of Negative over-prediction errors across script strata. The hypotheses derived from these questions, and their outcomes, are reported in the article.

