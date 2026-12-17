# Data card: African health claims (v0.1, draft)

Built by `notebooks/01_data_collection.ipynb` from two public sources. The data itself is not redistributed here; run the notebook to obtain it.

## Composition (first full run, 17 Dec 2026)

| Source | Rows | Label 0 (false) | Label 1 (true) | Not usable (-1) |
|---|---|---|---|---|
| AfrIFact, English | 842 | 283 | 284 | 275 |
| FACTors, African organisations, health filter | 1,258 | 1,072 | 87 | 99 |
| **Total** | **2,100** | **1,355** | **371** | **374** |

- FACTors organisations: Africa Check 1,066, Dubawa 192. Dates 2012 to 2025. No country field in either source.
- AfrIFact multilingual file: 851 claims in each of 11 languages (English plus Amharic, Hausa, Igbo, Swahili, Yoruba, Oromo, Shona, Twi, Wolof, Zulu).
- No exact duplicate claims. Claim length 5 to 105 words (median 15).

## Known problems found in the audit

1. **Headline leakage (FACTors).** For many rows `claim_text` is the fact-check headline, which often reveals the verdict ("No, ...", "hoax", "scam", "myth"). About 62% of false FACTors rows match such a cue, against about half of true rows. A model trained on these rows can learn the wording rather than the health content. Rows are flagged in `headline_cue`.
2. **Non-health rows (FACTors).** The keyword filter matches Covid-era words, so some scam, politics and lockdown stories pass. An informal read of a 50-row sample suggested roughly a third of FACTors rows were not health claims. Rows matched only on such words are marked `health_tier = context`.
3. **Class imbalance.** FACTors is about 92% false among binary rows. AfrIFact is balanced by design.
4. **Source mismatch.** AfrIFact claims were written by annotators against reference documents. They are not claims seen in the wild. "Not enough information" rows are often generic filler. Some AfrIFact rows are not about health.
5. **Label semantics.** Some FACTors "true" ratings attach to headlines that read as negations (for example, "no remedy for infertility"), so the label refers to the underlying claim, not the headline text.
6. **Spelling errors** appear in some AfrIFact claims. They were left as written.

## Clean subset

`african_health_claims_binary_clean.csv` keeps rows with a binary label, `health_tier = core` and no headline cue. Second run (17 Dec 2026): **861 rows**.

| Source | Label 0 (false) | Label 1 (true) | Total |
|---|---|---|---|
| AfrIFact, English | 283 | 284 | 567 |
| FACTors (Africa Check 192, Dubawa 102) | 263 | 31 | 294 |
| **Total** | **546** | **315** | **861** |

Of the 1,258 FACTors rows, 866 are `core` and 392 are `context`; 746 carry a headline cue. A read of a sample of the clean FACTors rows shows the filters help a lot but are not perfect: a few non-health rows remain (for example a celebrity-death rumour and a livestock-poisoning story), and some milder verdict wording survives ("falsely claims", "no miracle cure"). The FACTors part is small and still about 90% false, so treat it as an evaluation set, not a training set.

## Intended use and limits

For research on health misinformation detection, including testing how models behave across sources and languages. Report results per source. Do not treat output as a fact-checking verdict. The data reflects which claims fact-checkers chose to check. The 50-row spot-check sample has not yet been reviewed by a person, so the precision of the health filter and the label mapping is not yet measured.
