# African Health Misinformation Detector

An open pipeline for building a labelled dataset of African health claims, the first stage of a classifier that flags likely health misinformation circulating in African contexts.

**Status: early prototype.** The data collection pipeline is built. Model training, evaluation and the demo app are in progress (see the roadmap). No model results are reported here yet.

## Why this exists

Health misinformation spreads quickly in African information environments, and most public fact-checking data is not organised for African health contexts. This project assembles existing, openly accessible fact-check datasets into one consistent schema so that detection models can be trained and, importantly, audited for how well they work across African claims.

## What is in this repository

| Path | Purpose |
|---|---|
| `notebooks/01_data_collection.ipynb` | Loads two Hugging Face datasets, filters for African health content, normalises labels, merges, de-duplicates and exports CSVs |
| `requirements.txt` | Python dependencies |

## Data sources

- **AfrIFact** (`masakhane/afrifact`), health subset. A gated dataset: you need a Hugging Face account, a read token, and you must accept the dataset terms on its page.
- **FACTors** (`ealtuncu/FACTors`), claims from many IFCN-signatory fact-checking organisations. Public. The notebook keeps rows from African organisations and then filters for health content with a keyword list.

This repository does **not** redistribute either dataset. You download them yourself under their own terms.

## Output schema

`claim_text, verdict, binary_label, source, date, country`

`binary_label`: `1` = true or supported, `0` = false, refuted or misleading, `-1` = insufficient evidence (kept in the full file, excluded from the binary training subset).

The notebook writes two files: the full merged CSV and a binary-only subset for classifier training.

## Running it

1. Create a Hugging Face account and a read token at <https://huggingface.co/settings/tokens>.
2. Accept the AfrIFact terms at <https://huggingface.co/datasets/masakhane/afrifact>.
3. Open `notebooks/01_data_collection.ipynb` in Jupyter.
4. Run the first cell, then restart the kernel (Kernel > Restart & Run All). The restart is required so the upgraded `fsspec` is actually loaded.
5. When prompted, paste your token. It is entered with `getpass`, is not displayed, and is never written to the notebook. You can alternatively set the `HF_TOKEN` environment variable.

If AfrIFact is unavailable, the notebook continues with FACTors only and says so.

## Known limitations

- The health filter for FACTors is a keyword list. It can include non-health claims and miss some health claims. A manual spot-check of a random sample is the next quality step.
- Verdict wording differs across fact-checkers, so the mapping to `binary_label` is a simplification that needs validation.
- Exact-text de-duplication only. Near-duplicates are not yet removed.
- Coverage is uneven across countries and languages, and the labelled data comes from fact-checking organisations, so it reflects the claims they chose to check.

## Roadmap

1. Data quality review: exploratory analysis and manual spot-check of labels
2. Baselines: TF-IDF with logistic regression and SVM on the binary subset
3. Fine-tuned transformer models (DistilBERT, and an African-language model such as AfroXLMR)
4. Evaluation: macro F1, precision, recall, confusion matrix, and performance broken down by country and source
5. Plain-language explanation layer for verdicts
6. Streamlit demo

## Responsible use

This is a research tool, not a fact-checking authority. Model outputs should support human fact-checkers and public-health communicators, not replace them. Evaluation across countries and languages is part of the plan precisely because accuracy on one context does not carry over to another.

## Author

Promise Chigozie Amaechi, Enugu, Nigeria. Data scientist and AI/ML engineer.

## Licence

Code is released under the MIT Licence (see `LICENSE`). The datasets it downloads are governed by their own licences and terms.
