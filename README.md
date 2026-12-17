# African Health Misinformation Detector

An open pipeline for building a labelled dataset of African health claims, the first stage of a classifier that flags likely health misinformation circulating in African contexts, including claims written in African languages.

**Status: early prototype.** The data collection pipeline is built and has been through a first audit (see below). Model training, evaluation and the demo app have not started yet. No model results are reported here.

## Why this exists

Health misinformation spreads quickly in African information environments, yet public fact-checking data is rarely organised around African health contexts or African languages. This project assembles existing public datasets into one consistent schema so detection models can be trained and, importantly, audited for how well they work across sources, countries and languages.

## What is in this repository

| Path | Purpose |
|---|---|
| `notebooks/01_data_collection.ipynb` | Loads two Hugging Face datasets, filters for African health content, maps labels to one scheme, merges, de-duplicates, exports CSVs and a 50-row spot-check sample |
| `DATA_CARD.md` | Measured counts, known problems and intended use of the dataset |
| `governance-prototype/` | Draft community data-use record schema and validator (strawman for co-design) |
| `requirements.txt` | Python dependencies |

## Data sources

| Source | What it contains | Notes |
|---|---|---|
| **AfrIFact** (`masakhane/afrifact`, health subset) | Claims in English and 10 African languages (Amharic, Hausa, Igbo, Swahili, Yoruba, Oromo, Shona, Twi, Wolof, Zulu), labelled `supports`, `refutes` or `Not_Enough_Information` | Gated: needs a Hugging Face account, a read token, and acceptance of the dataset terms. Claims are annotated against reference documents, so they are **not** claims collected from social media |
| **FACTors** (`ealtuncu/FACTors`) | About 118,000 real-world claims rated by many fact-checking organisations | Public. The notebook keeps rows from African organisations, then applies a health filter |

The two sources differ in nature (annotated claims against documents versus real-world claims), so every row carries a `source_type` field. Results should be reported per source, not only overall.

This repository does **not** redistribute either dataset. You download them yourself under their own terms.

## Output schema

`claim_text, language, verdict, binary_label, source, source_type, organisation, date, url, group_id, health_tier, headline_cue`

- `binary_label`: `1` = true or supported, `0` = false, refuted or misleading, `-1` = not usable for binary training (partially true, other, unverifiable, not enough information). The `-1` rows stay in the full file.
- `group_id` identifies the original claim, so train/test splits can keep all versions of a claim together.
- `health_tier`: `core` (specific health terms) or `context` (matched only on Covid-era or generic words such as lockdown, mask, hospital, WHO). `headline_cue`: true when the fact-check headline gives its verdict away ("No, ...", "hoax", "scam"). See `DATA_CARD.md`.
- Country is not provided by either source and is not inferred.

Files written by the notebook: the full merged CSV, a binary-only CSV, a **clean binary CSV** (core health claims with no headline cue; use this one for modelling), a long-format multilingual AfrIFact CSV, and `spot_check_sample.csv` (50 random rows for manual review).

## Running it

1. Create a Hugging Face account and a read token at <https://huggingface.co/settings/tokens>.
2. Accept the AfrIFact terms at <https://huggingface.co/datasets/masakhane/afrifact>.
3. Open the notebook in Google Colab: <https://colab.research.google.com/github/Promise-lytics/african-health-misinfo-detector/blob/main/notebooks/01_data_collection.ipynb>
4. Run the first cell, restart the runtime, then Run All. The restart makes sure the upgraded `fsspec` is loaded.
5. Paste your token when prompted. It is entered with `getpass`, is not displayed, and is never written to the notebook. Alternatively set the `HF_TOKEN` environment variable.

If one dataset fails to load, the notebook continues with the other and says so.

## First-run audit

The first run of the pipeline produced 2,097 candidate rows and showed two faults, both now fixed:

1. Labels were not mapped, because the parser looked for the wrong column names. Every row ended up with an "unusable" label. The label columns are `class` (AfrIFact) and `normalised_rating` (FACTors).
2. The health keyword filter was too loose. About a third of FACTors rows passed only on ambiguous words such as "who", "child" or "die", and included non-health claims. The filter now requires a strong health term, the capitalised acronym WHO, or at least two different weak terms.

The notebook also stops with an error if the binary subset is empty, so this kind of failure cannot pass silently. The corrected notebook was then run on the real data. That second audit found headline leakage and remaining non-health rows, which the `headline_cue` and `health_tier` columns and the clean file now address. Details and counts are in `DATA_CARD.md`. No person has yet reviewed the spot-check sample.

## Known limitations

- The health filter is rule-based and will still include some non-health claims and miss some health claims. A manual spot-check is the next quality step.
- Verdict wording differs across fact-checkers, so the mapping to `binary_label` is a simplification that needs validation.
- Exact-text de-duplication only. Near-duplicates are not removed.
- FACTors is heavily skewed towards false claims, so the binary subset is imbalanced.
- Coverage is uneven across organisations, and the data reflects which claims fact-checkers chose to check.

## Roadmap

1. Data quality review: manual spot-check and a data card with measured counts
2. Baselines: TF-IDF with logistic regression and SVM on the binary subset, split by `group_id`
3. Fine-tuned transformer models (DistilBERT; a multilingual model for the African-language claims)
4. Evaluation: macro F1, precision, recall, confusion matrix, broken down by source and language
5. Plain-language explanation layer for verdicts
6. Streamlit demo

## Responsible use

This is a research tool, not a fact-checking authority. Model outputs should support human fact-checkers and public-health communicators, not replace them. Evaluation across sources and languages is part of the plan because accuracy in one context does not carry over to another.

## Author

Promise Chigozie Amaechi, Enugu, Nigeria. Data scientist and AI/ML engineer.

## Licence

Code is released under the MIT Licence (see `LICENSE`). The datasets it downloads are governed by their own licences and terms.
