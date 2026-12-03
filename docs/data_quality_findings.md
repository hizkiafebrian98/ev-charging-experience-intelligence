# Data Quality and Exploratory Analysis Findings

## 1. Executive Summary

This document records the data quality assessment and exploratory analysis of the EV charging mobile application review dataset acquired from the Apple App Store US storefront.

The dataset contains 2,250 customer reviews across five EV charging applications:

- Blink Charging
- ChargePoint
- EVgo
- Electrify America
- PlugShare

The assessment examined dataset integrity, rating distribution, application-level differences, review text characteristics, language suitability, temporal coverage, and app-version metadata.

Following language assessment and exclusion of neutral ratings, the final provisional binary classification population consists of **2,016 English-language reviews**:

- Dissatisfied: 1,524 (75.60%)
- Satisfied: 492 (24.40%)

The dataset is considered suitable for baseline NLP experimentation using TF-IDF and Logistic Regression, subject to the documented sampling and labeling limitations.

## 2. Dataset Overview

| Attribute | Result |
|---|---|
| Total records | 2,250 |
| Applications | 5 |
| Reviews per application | 450 |
| Total columns | 11 |
| Unique review IDs | 2,250 |
| Duplicate review IDs | 0 |
| Duplicate full rows | 0 |
| Review date range | August 25, 2024 – December 1, 2026 |
| Storefront | US |
| Source | Apple App Store customer review RSS feeds |

The dataset contains the following fields:

`review_id`, `app_name`, `app_id`, `review_title`, `review_text`, `rating`, `review_date`, `app_version`, `storefront`, `source_page`, and `source_url`.

The `review_date` field represents the RSS `updated` timestamp. It should not automatically be interpreted as the original review submission date.

## 3. Data Completeness and Integrity

### 3.1 Missing values

Three records have missing `app_version` values.

| Column | Missing records | Missing percentage |
|---|---:|---:|
| app_version | 3 | 0.13% |
| All other columns | 0 | 0% |

All three missing app-version values belong to PlugShare.

### 3.2 Duplicate assessment

| Validation | Result |
|---|---:|
| Total records | 2,250 |
| Unique review IDs | 2,250 |
| Duplicate review IDs | 0 |
| Duplicate full rows | 0 |

### 3.3 Rating integrity

All ratings fall within the valid range of 1–5.

**Decision:** Retain all original records. Do not remove the three records with missing app-version metadata.

## 4. Rating Distribution and Target Definition

### 4.1 Original rating distribution

| Rating | Reviews | Percentage |
|---|---:|---:|
| 1 star | 1,315 | 58.44% |
| 2 stars | 232 | 10.31% |
| 3 stars | 186 | 8.27% |
| 4 stars | 98 | 4.36% |
| 5 stars | 419 | 18.62% |
| **Total** | **2,250** | **100%** |

### 4.2 Candidate satisfaction labels

The following rating-based mapping was selected:

| Rating | Label |
|---|---|
| 1–2 stars | Dissatisfied |
| 3 stars | Neutral |
| 4–5 stars | Satisfied |

Original population:

| Label | Reviews | Percentage |
|---|---:|---:|
| Dissatisfied | 1,547 | 68.76% |
| Neutral | 186 | 8.27% |
| Satisfied | 517 | 22.98% |

The labels are rating-derived satisfaction proxies. They are not independently annotated sentiment labels.

The `rating` field must not be used as a predictor because it directly determines the target label.

## 5. Application-Level Rating Differences

Each application contributes 450 reviews.

| Application | Dissatisfied | Neutral | Satisfied |
|---|---:|---:|---:|
| Blink Charging | 379 | 29 | 42 |
| ChargePoint | 378 | 42 | 30 |
| EVgo | 223 | 32 | 195 |
| Electrify America | 371 | 36 | 43 |
| PlugShare | 196 | 47 | 207 |

After excluding neutral ratings:

| Application | Dissatisfied | Satisfied | Binary total | Dissatisfied % |
|---|---:|---:|---:|---:|
| Blink Charging | 379 | 42 | 421 | 90.02% |
| ChargePoint | 378 | 30 | 408 | 92.65% |
| EVgo | 223 | 195 | 418 | 53.35% |
| Electrify America | 371 | 43 | 414 | 89.61% |
| PlugShare | 196 | 207 | 403 | 48.64% |

The applications exhibit substantial differences in rating-derived satisfaction distributions.

ChargePoint has the highest dissatisfied proportion, while PlugShare has a slightly higher satisfied proportion.

These differences should not be interpreted as objective measurements of application quality. The dataset is a recent-review sample, not a representative survey or controlled comparison.

Application identity will be retained as metadata but excluded from the initial text-only model predictors to reduce application-specific confounding.

## 6. Review Text Quality

### 6.1 Text completeness

| Assessment | Result |
|---|---:|
| Empty review titles | 0 |
| Empty review bodies | 0 |
| Duplicate title occurrences beyond first occurrence | 193 |
| Exact duplicate review-body occurrences beyond first occurrence | 4 |

Repeated titles and review bodies were retained. Repeated wording does not necessarily indicate duplicate customer records.

### 6.2 Review length

Review body word-count statistics:

| Statistic | Word count |
|---|---:|
| Mean | 43.02 |
| Standard deviation | 45.44 |
| Minimum | 1 |
| 10th percentile | 6 |
| 25th percentile | 15 |
| Median | 30 |
| 75th percentile | 55.75 |
| 90th percentile | 94 |
| 95th percentile | 129 |
| Maximum | 486 |

The mean is higher than the median, indicating a right-skewed distribution.

Short reviews are present:

| Length | Records | Percentage |
|---|---:|---:|
| 1 word | 25 | 1.11% |
| 2 words or fewer | 70 | 3.11% |
| 5 words or fewer | 187 | 8.31% |
| 10 words or fewer | 393 | 17.47% |

Short reviews can still contain meaningful feedback, such as complaints about charging failures or application malfunctions.

**Decision:** Retain short reviews and repeated text at this stage. Do not impose a minimum review-length threshold during data quality assessment.

## 7. Language Assessment

### 7.1 Automatic detection

The initial language assessment used `langdetect`.

Initial results:

| Classification | Records | Percentage |
|---|---:|---:|
| English detected | 2,178 | 96.80% |
| Too short to assess | 32 | 1.42% |
| Other detected languages | 40 | 1.78% |

A second detector, `langid`, was used to cross-check the 40 flagged records.

The detectors agreed on 21 records and disagreed on 19. Manual inspection demonstrated that detector agreement and confidence scores were not sufficient to establish language accurately.

### 7.2 Final manually adjudicated distribution

| Language classification | Records | Percentage |
|---|---:|---:|
| English | 2,200 | 97.78% |
| Ambiguous | 33 | 1.47% |
| Spanish | 16 | 0.71% |
| Ukrainian | 1 | 0.04% |
| **Total** | **2,250** | **100%** |

All 40 automatically flagged records were manually adjudicated.

### 7.3 Language decision

- English reviews are eligible for English-language NLP.
- Confirmed Spanish and Ukrainian reviews are excluded from the English-language modeling population.
- Ambiguous reviews are excluded from the English-language modeling population.
- All original records remain in the raw dataset.

The manual assessment was targeted at automatically flagged records. It does not constitute a guarantee that every unflagged review is English.

## 8. Temporal Coverage

### 8.1 Overall date range

- Earliest review timestamp: August 25, 2024.
- Latest review timestamp: December 1, 2026.

### 8.2 Application-level date coverage

| Application | Earliest timestamp | Latest timestamp |
|---|---|---|
| Blink Charging | June 19, 2025 | December 1, 2026 |
| ChargePoint | July 13, 2026 | December 1, 2026 |
| EVgo | March 21, 2025 | November 28, 2026 |
| Electrify America | September 18, 2024 | November 30, 2026 |
| PlugShare | August 25, 2024 | November 30, 2026 |

ChargePoint has substantially narrower temporal coverage than the other applications.

### 8.3 Monthly distribution

The monthly review counts are uneven.

Selected observations:

| Month | Reviews | Percentage |
|---|---:|---:|
| July 2025 | 97 | 4.31% |
| August 2025 | 106 | 4.71% |
| July 2026 | 236 | 10.49% |
| August 2026 | 149 | 6.62% |
| September 2026 | 136 | 6.04% |
| October 2026 | 145 | 6.44% |
| November 2026 | 161 | 7.16% |
| December 2026 | 5 | 0.22% |

July 2026 has the highest collected review count, largely because 148 ChargePoint reviews fall in that month.

December 2026 is an incomplete month because collection coverage ends on December 1.

### 8.4 Temporal interpretation

The dataset was acquired using a fixed number of recent RSS pages per application, not through random sampling.

Consequently:

- Monthly counts do not represent actual monthly App Store review volume.
- Applications have unequal historical coverage.
- Cross-application comparisons may be affected by temporal differences.
- The dataset should not be treated as a balanced longitudinal sample.

## 9. App-Version Coverage

### 9.1 Version completeness and diversity

| Application | Reviews | Missing versions | Distinct versions |
|---|---:|---:|---:|
| Blink Charging | 450 | 0 | 15 |
| ChargePoint | 450 | 0 | 10 |
| EVgo | 450 | 0 | 42 |
| Electrify America | 450 | 0 | 27 |
| PlugShare | 450 | 3 | 38 |

Overall, 2,247 records (99.87%) contain app-version metadata.

### 9.2 Most frequent versions

| Application | Most frequent version | Reviews |
|---|---|---:|
| Blink Charging | 3.1.34 | 79 |
| ChargePoint | 7.3.2 | 101 |
| EVgo | 26.4.0 | 32 |
| Electrify America | 7.18.0 | 69 |
| PlugShare | 7.23.1 | 45 |

Version identifiers are application-specific and should not be compared directly across different applications.

The recorded app version is useful descriptive metadata, but it does not establish that a particular version caused the reported customer experience.

**Decision:** Preserve `app_version` for descriptive analysis. Exclude it from the initial text-only dissatisfaction model.

## 10. Final Modeling Population

The final modeling population was obtained by applying two restrictions:

1. Retain reviews classified as English.
2. Exclude neutral ratings from binary classification.

### 10.1 Population reduction

| Stage | Records | Percentage of original |
|---|---:|---:|
| Original dataset | 2,250 | 100% |
| English reviews | 2,200 | 97.78% |
| English binary reviews | 2,016 | 89.60% |

### 10.2 Final binary target distribution

| Label | Reviews | Percentage |
|---|---:|---:|
| Dissatisfied | 1,524 | 75.60% |
| Satisfied | 492 | 24.40% |
| **Total** | **2,016** | **100%** |

The class ratio is approximately 3.10:1.

### 10.3 Application-level modeling population

| Application | Dissatisfied | Satisfied | Binary total | Dissatisfied % |
|---|---:|---:|---:|---:|
| Blink Charging | 370 | 42 | 412 | 89.81% |
| ChargePoint | 376 | 30 | 406 | 92.61% |
| EVgo | 219 | 182 | 401 | 54.61% |
| Electrify America | 367 | 42 | 409 | 89.73% |
| PlugShare | 192 | 196 | 388 | 49.48% |
| **Total** | **1,524** | **492** | **2,016** | **75.60%** |

All five applications retain observations from both classes.

However, some applications have relatively few satisfied reviews, which may make their individual evaluation metrics less stable.

## 11. Sampling Limitations and Risks

The following limitations must be considered throughout subsequent modeling and interpretation.

| Limitation | Implication |
|---|---|
| Fixed nine-page retrieval per application | The dataset is not a random sample |
| Recent-review-oriented retrieval | Older reviews are underrepresented |
| Different date ranges across applications | Cross-application comparisons have temporal confounding |
| US storefront | Does not establish reviewer residence |
| Unequal rating distributions | Class composition differs by application |
| Rating-derived target | Labels are satisfaction proxies, not independent sentiment annotations |
| Automatic language detection | Some classifications require manual adjudication |
| Undocumented RSS pagination behavior | Retrieval behavior is not guaranteed to remain stable |
| 2,016 binary observations | Limits the complexity and generalization claims of the model |

## 12. Modeling Decisions

The following decisions are carried forward into Phase 3 and subsequent modeling.

1. Use the 2,016 English-language binary reviews as the provisional modeling population.
2. Retain the original raw dataset unchanged.
3. Use TF-IDF as the initial text representation.
4. Use Logistic Regression as the baseline classifier.
5. Exclude `rating` from predictors to prevent target leakage.
6. Exclude `app_name` and `app_version` from the initial text-only model predictors.
7. Preserve application identity and version as metadata for diagnostic analysis.
8. Use stratified train/test splitting.
9. Report precision, recall, F1-score, macro F1, balanced accuracy, confusion matrix, and PR-AUC.
10. Report per-application sample sizes alongside application-level evaluation metrics.

## 13. Final Feasibility Decision

**Decision: Proceed to Phase 3 — Text Preparation and Feature Engineering.**

The dataset is suitable for an exploratory baseline NLP classification project.

Supporting factors:

- 2,250 collected records across five applications.
- 2,200 reviews classified as English.
- 2,016 eligible binary observations.
- No missing review titles or review bodies.
- No duplicate review IDs or duplicate full rows.
- Both target classes are represented across all five applications.
- App-version metadata is 99.87% complete.

The project must remain transparent about the rating-derived target, class imbalance, unequal temporal coverage, and non-random recent-review sampling.

The dataset supports baseline experimentation, but it does not establish representative customer sentiment across the broader EV charging market.

---

**Phase 2 Status: Complete — pending documentation and Git closure.**

**Next Phase:** Phase 3 — Text Preparation and Feature Engineering.