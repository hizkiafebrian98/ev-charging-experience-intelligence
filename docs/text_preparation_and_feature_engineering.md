# Text Preparation and Feature Engineering

## 1. Overview

Phase 3 prepared the Apple App Store EV charging application reviews for text-based predictive modeling.

The objective was to transform the reviewed dataset into a consistent English-language modeling population, apply conservative text normalization, establish a reproducible training and testing split, and extract numerical text features using TF-IDF.

The work retained the original review content and rating-derived target labels. No aggressive linguistic transformations or arbitrary review-length filters were applied.

**Notebook:** `notebooks/03_text_preparation_and_feature_engineering.ipynb`

**Input dataset:** `data/raw/apple_app_store_ev_charging_reviews.csv`

**Output:** Prepared modeling population, normalized review text, train/test partitions, and TF-IDF feature matrices.

---

## 2. Input Dataset and Modeling Population

The raw dataset contained 2,250 reviews across five EV charging applications.

| Application | Raw reviews |
|---|---:|
| Blink Charging | 450 |
| ChargePoint | 450 |
| EVgo | 450 |
| Electrify America | 450 |
| PlugShare | 450 |
| **Total** | **2,250** |

### 2.1 Language identification

Language identification was reproduced from Phase 2 using `langdetect`, with a fixed random seed.

The automated language detection results were supplemented by manual assessment of 40 flagged records. Manual overrides were applied to correct English false positives, identify Spanish and Ukrainian reviews, and classify one review as ambiguous.

The resulting language distribution was:

| Language classification | Reviews | Percentage |
|---|---:|---:|
| English | 2,200 | 97.78% |
| Ambiguous | 33 | 1.47% |
| Spanish | 16 | 0.71% |
| Ukrainian | 1 | 0.04% |
| **Total** | **2,250** | **100%** |

The English classification is provisional. Manual assessment focused on automatically flagged records and does not guarantee that every unflagged review is English.

### 2.2 Binary classification population

The target definition established in Phase 2 was retained:

- Ratings of 1–2: Dissatisfied (1)
- Rating of 3: Neutral (excluded from binary classification)
- Ratings of 4–5: Satisfied (0)

Only English-language reviews with binary target labels were retained for modeling.

| Population | Reviews |
|---|---:|
| Raw dataset | 2,250 |
| English-language reviews | 2,200 |
| English-language binary reviews | 2,016 |
| Dissatisfied | 1,524 |
| Satisfied | 492 |

The resulting target distribution was:

| Target | Count | Percentage |
|---|---:|---:|
| Dissatisfied | 1,524 | 75.60% |
| Satisfied | 492 | 24.40% |
| **Total** | **2,016** | **100%** |

The binary target is derived from customer ratings. It represents a rating-based dissatisfaction proxy rather than an independently human-annotated sentiment label.

---

## 3. Text Preparation

### 3.1 Combining review title and body

The review title and review body were combined into a single text field.

```python
binary_english_reviews["combined_text"] = (
    binary_english_reviews["review_title"].fillna("").astype(str)
    + " "
    + binary_english_reviews["review_text"].fillna("").astype(str)
).str.strip()

X_text = binary_english_reviews["combined_text"].copy()
```

This retained information from both parts of each review.

The resulting dataset contained 2,016 records, with no missing or empty combined text values.

### 3.2 Text normalization

A conservative normalization procedure was applied:

```python
import re

def normalize_review_text(text):
    text = text.lower()
    text = text.replace("’", "'").replace("‘", "'")
    text = re.sub(r"\s+", " ", text)
    return text.strip()

binary_english_reviews["normalized_text"] = (
    binary_english_reviews["combined_text"].apply(normalize_review_text)
)

X_text_normalized = binary_english_reviews["normalized_text"].copy()
```

The normalization procedure performed the following operations:

1. Converted text to lowercase.
2. Standardized curly apostrophes to straight apostrophes.
3. Collapsed repeated whitespace into single spaces.
4. Removed leading and trailing whitespace.

The procedure did not perform stemming, lemmatization, spelling correction, or aggressive punctuation removal.

The resulting normalized text contained 2,016 records, with no missing or empty values.

### 3.3 Text preprocessing decisions

The following decisions were retained:

| Element | Decision | Rationale |
|---|---|---|
| Negation | Preserve | Expressions such as "does not", "can't", "never", and "not working" may indicate dissatisfaction. |
| Contractions | Preserve | Contractions may carry important meaning. |
| EV terminology | Preserve | Technical terms may describe charging-related problems. |
| Punctuation | Preserve initially | Avoid removing potentially useful linguistic information prematurely. |
| Numbers | Preserve initially | Numerical expressions may contain useful review context. |
| Stopwords | Do not remove indiscriminately | Common words can contribute to contextual meaning. |
| Stemming | Not applied | Avoid unnecessarily changing customer terminology. |
| Lemmatization | Not applied | Retain original word forms. |
| Spelling correction | Not applied | Avoid introducing subjective transformations. |
| Review length filtering | Not applied | Short reviews remain part of the customer feedback population. |

These decisions prioritize information preservation and reproducibility over aggressive preprocessing.

---

## 4. Training and Testing Split

The English-language binary classification population was divided into training and testing subsets using a stratified split.

```python
from sklearn.model_selection import train_test_split

X = binary_english_reviews["normalized_text"]
y = binary_english_reviews["dissatisfaction"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)
```

The split allocated 80% of observations to training and 20% to testing.

### 4.1 Split results

| Dataset | Total | Dissatisfied | Satisfied | Dissatisfied rate |
|---|---:|---:|---:|---:|
| Training | 1,612 | 1,219 | 393 | 75.62% |
| Testing | 404 | 305 | 99 | 75.50% |
| **Total** | **2,016** | **1,524** | **492** | **75.60%** |

Stratification maintained approximately the same target distribution across both subsets.

The fixed `random_state=42` supports reproducibility.

The test set was reserved for model evaluation and was not used to fit the TF-IDF vocabulary or inverse document frequency weights.

---

## 5. TF-IDF Feature Extraction

### 5.1 Vectorization configuration

Term Frequency–Inverse Document Frequency (TF-IDF) was used to transform normalized review text into numerical feature vectors.

The selected configuration was:

```python
from sklearn.feature_extraction.text import TfidfVectorizer

tfidf_vectorizer = TfidfVectorizer(
    lowercase=False,
    ngram_range=(1, 2),
    min_df=2,
    max_df=0.95,
    max_features=None,
    sublinear_tf=True,
    stop_words=None
)

X_train_tfidf = tfidf_vectorizer.fit_transform(X_train)
X_test_tfidf = tfidf_vectorizer.transform(X_test)
```

### 5.2 Parameter decisions

| Parameter | Value | Explanation |
|---|---|---|
| `lowercase` | `False` | Text was already normalized to lowercase. |
| `ngram_range` | `(1, 2)` | Includes unigrams and bigrams to capture individual terms and short phrases. |
| `min_df` | `2` | Excludes terms appearing in fewer than two training documents. |
| `max_df` | `0.95` | Excludes terms appearing in more than 95% of training documents. |
| `max_features` | `None` | Does not impose an arbitrary vocabulary-size limit. |
| `sublinear_tf` | `True` | Applies sublinear term-frequency scaling. |
| `stop_words` | `None` | Retains stopwords and potentially meaningful contextual expressions. |

The vectorizer was fitted exclusively on the training data. The fitted vectorizer was then used to transform the test data.

This prevents information from the test set from influencing vocabulary construction or IDF estimation.

### 5.3 Feature matrix results

| Metric | Training | Testing |
|---|---:|---:|
| Observations | 1,612 | 404 |
| Features | 10,820 | 10,820 |
| Non-zero entries | 93,393 | 20,944 |
| Matrix sparsity | 99.46% | — |

Both matrices contained 10,820 features.

The high sparsity is expected for TF-IDF representations because individual reviews contain only a small subset of the vocabulary.

---

## 6. Vocabulary and Feature Validation

The resulting vocabulary was inspected to confirm that relevant charging-related terminology and expressions were represented.

Selected terms and phrases successfully identified in the vocabulary included:

- `charging`
- `charger`
- `station`
- `customer service`
- `payment`
- `does not`
- `not working`
- `never works`
- `charging station`
- `fast charging`

The inspection confirmed that both individual terms and selected two-word expressions were retained.

Numerical tokens and date-related expressions were also present. No additional filtering was introduced because the available evidence did not establish that their removal would improve model quality.

### 6.1 Feature matrix validation

The following checks were completed:

- Training and testing matrices had matching feature dimensions.
- Feature counts were consistent with the fitted vocabulary.
- Matrix dimensions were consistent with the corresponding observation counts.
- No NaN or infinite values were found in the feature matrices.
- The labels and feature matrices were aligned.
- The vectorizer was fitted on training data only.

The original TF-IDF configuration was retained after validation. No arbitrary parameter changes were made.

---

## 7. Final Phase 3 Outputs

Phase 3 produced the following analytical assets:

| Output | Description |
|---|---|
| `combined_text` | Combined review title and body. |
| `normalized_text` | Conservatively normalized review text. |
| `manual_language` | Final language classification incorporating manual overrides. |
| `dissatisfaction` | Binary rating-derived target. |
| `X_train`, `X_test` | Training and testing text partitions. |
| `y_train`, `y_test` | Corresponding target partitions. |
| `tfidf_vectorizer` | Fitted TF-IDF vectorizer. |
| `X_train_tfidf` | Training feature matrix. |
| `X_test_tfidf` | Testing feature matrix. |

These outputs provide the input required for the baseline predictive modeling work in Phase 4.

---

## 8. Methodological Considerations and Limitations

The following limitations should be considered when interpreting subsequent modeling results.

### 8.1 Rating-derived target

Dissatisfaction is inferred from customer ratings rather than independent sentiment annotation.

A review's written content may not always align with its rating. Mixed experiences, feature requests, or rating-text disagreement can therefore introduce classification noise.

### 8.2 Language classification

The English-language population was established through automated detection and manual assessment of flagged records.

The manual assessment was not an exhaustive linguistic audit of all 2,250 reviews.

### 8.3 Dataset size and class imbalance

The final binary modeling population contains 2,016 observations, with 75.60% dissatisfied reviews and 24.40% satisfied reviews.

The class distribution should be considered when selecting evaluation metrics and interpreting model performance.

### 8.4 Application-level differences

The five applications have substantially different rating distributions.

Application identity was retained as metadata but excluded from the initial text-only feature set. Application identity and version were not included as initial predictors.

Subsequent evaluation should consider whether model performance varies across applications.

### 8.5 Sampling limitations

The dataset represents a fixed collection of recent-oriented U.S. App Store storefront reviews. It is not a random or historically representative sample of all EV charging customers.

The collected records also have unequal temporal coverage across applications.

Consequently, the resulting model should not be interpreted as a representative estimate of dissatisfaction across the entire EV charging market.

### 8.6 Text representation limitations

TF-IDF captures term frequency and document-level importance but does not fully represent semantic context, sarcasm, or complex relationships between phrases.

The selected configuration is a baseline feature-extraction approach, not a claim that it is the optimal representation.

---

## 9. Phase 3 Completion Assessment

Phase 3 completed the preparation of the English-language binary review population, conservative text normalization, stratified data splitting, TF-IDF extraction, and feature validation.

The resulting feature matrices are suitable for baseline text classification.

**Phase 3 status: Work completed; formal documentation and Git closure pending.**

The notebook and this document should be reviewed together before the phase is formally closed.

---

## 10. Handoff to Phase 4 — Baseline Predictive Modeling

Phase 4 uses the prepared training and testing datasets and TF-IDF feature matrices to establish a baseline dissatisfaction classifier.

The initial model selected is Logistic Regression with balanced class weights.

The modeling work should:

1. Train a baseline Logistic Regression classifier.
2. Evaluate predictions using the untouched test set.
3. Report class-specific precision, recall, and F1-score.
4. Report macro F1, balanced accuracy, and PR-AUC.
5. Inspect model coefficients.
6. Analyze misclassified reviews.
7. Document limitations and potential improvements.

The target positive class is Dissatisfied (`1`).

The original rating-derived labels must remain unchanged during model evaluation. The `rating` column must not be used as a predictor because it directly determines the target.

**Phase 4 baseline results are documented separately and should not be treated as part of the Phase 3 feature-engineering results.**