# Data release (minimal data set)

This folder contains everything needed to reproduce every table and figure in the
article from the model outputs. **It contains no comment or caption text.** The
comment texts are user-generated Facebook content and are available only under
restricted access (see "Comment texts" below).

## Contents

| Folder | Content |
|---|---|
| `labels/labels.csv` | One row per comment (46,395): `id`, `post_id`, `split` (train/val/test), `script_type`, `sentiment` (intended sentiment), `is_sarcastic` |
| `subsets/` | Comment identifiers of the evaluation subsets: `test_C1.txt` (318), `test_C2.txt` (1,000), `test_full.txt` (6,875), `pilot_val_300.txt` (validation pilot) |
| `encoder_predictions/` | XLM-RoBERTa test-set predictions per architecture, scale and seed (sentiment-only `sent` = exp6, multi-task `mt` = exp7, hierarchical `hier` = exp8, oracle = exp9). Probability columns are empty: the saved files hold labels only |
| `llm_predictions/` | One JSONL file per LLM or hybrid test run (L1–L4, L6, A1, L4B, L4C; HY1, HY3, HY1B, HY1C per detector seed). Free-text fields (rationales, agent reasons, extracted targets) are removed; labels, retrieved and cited example ids, parse status, tokens and cost are kept |

Identifiers (`P<post>C<comment>`) are internal to this corpus and do not link to
Facebook accounts or URLs.

## Comment texts

Comment and caption texts cannot be shared publicly because they are user-generated
content governed by the platform's terms. They are available for non-commercial
research use on request; the contact is given in the article's Data Availability
statement.

## Licence

CC BY 4.0 (see `LICENSE` in this folder). Code in the rest of the repository is
under the MIT licence.
