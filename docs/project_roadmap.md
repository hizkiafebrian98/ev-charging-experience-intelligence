# Project 03 — Master Roadmap
## EV Charging Experience Intelligence

**Target duration:** 3 weeks / approximately 15 working days.
**Primary discipline:** Data Science.
**Primary focus:** NLP-based customer dissatisfaction prediction and complaint analysis.

---

# Project Progress Tracker

| Phase | Description | Status |
|---:|---|---|
| 0 | Project Initialization and Scope | Completed |
| 1 | Dataset Acquisition and Source Assessment | Completed |
| 2 | Data Quality and Exploratory Analysis | Completed |
| 3 | Text Preparation and Feature Engineering | Completed |
| 4 | Baseline Predictive Modeling | Completed |
| 5 | Advanced NLP Model | Completed |
| 6 | Complaint and Topic Intelligence | Next |
| 7 | Business Interpretation | Pending |
| 8 | Streamlit Application and Portfolio Publication | Pending |

**Current phase:** Phase 5 — Advanced NLP Model (closure and Git review).

**Next phase:** Phase 6 — Complaint and Topic Intelligence.

---

## Phase 0 — Project Initialization and Scope

**Objective:** Establish the project foundation, documentation, repository, and Git conventions.

Deliverables:
- Project charter.
- Master roadmap.
- Repository structure.
- `.gitignore`.
- `requirements.txt`.
- Initial README.
- Initial Git commit.

Acceptance criteria:
- Scope and objectives documented.
- Required directories established.
- Configuration files created.
- Git initialized on main.
- Initial commit and GitHub push confirmed.

## Phase 1 — Dataset Acquisition and Source Assessment

**Objective:** Acquire and validate the selected U.S. public EV charging review dataset or a suitable replacement.

Analytical questions:
- Is the dataset accessible?
- Is its source verifiable?
- Is its license or permitted usage documented?
- Does it contain review text and numerical ratings?
- Does it support the intended prediction task?

Deliverables:
- Raw dataset, where legally accessible.
- Source attribution.
- Data dictionary.
- Acquisition documentation.
- Dataset feasibility decision.

Acceptance criteria:
- Data availability verified.
- Permitted usage assessed.
- Required fields identified.
- Dataset suitability established.

**Deadline:** Maximum two working days for acquisition.

### Phase 1 — Acquisition Outcome and Decisions

**Status:** Complete — Git commit and push confirmed.

#### Original dataset decision

The original research dataset described in *Understanding EV Charging Pain Points Through Deep Learning Analysis* (2025) could not be verified as publicly downloadable within the acquisition window.

The project therefore adopted an alternative dataset based on publicly accessible Apple App Store reviews of EV charging applications.

#### Selected replacement dataset

Five applications were selected:

- ChargePoint
- PlugShare
- EVgo
- Electrify America
- Blink Charging

Source: Apple App Store U.S. storefront customer-review RSS feeds.

#### Acquisition results

| Metric | Result |
|---|---:|
| Applications | 5 |
| Pages per application | 9 |
| Reviews per application | 450 |
| Total acquired reviews | 2,250 |
| Unique review IDs | 2,250 |
| Duplicate review IDs | 0 |
| Missing values in required acquisition fields | 0 |
| Candidate binary modeling records | 2,064 |

Raw dataset:

`data/raw/apple_app_store_ev_charging_reviews.csv`

The raw dataset remains local and is excluded from Git.

#### Target-label decision

- 1–2 stars: Dissatisfied
- 3 stars: Neutral — excluded from initial binary modeling
- 4–5 stars: Satisfied

Candidate binary modeling distribution:

- Dissatisfied: 1,547 (75.0%)
- Satisfied: 517 (25.0%)

Rating will be used only to derive the target and will not be included as a model predictor.

#### Important limitations

1. The acquired sample is below the original preferred target of 5,000 usable records.
2. The sample is based on recent accessible RSS pages, not a random sample of all historical reviews.
3. Review date coverage differs substantially across applications.
4. Rating distributions differ considerably across applications.
5. The U.S. storefront does not establish reviewer country of residence.
6. The public RSS endpoint is not documented as a customer-review retrieval endpoint in Apple's published Search API documentation.
7. Raw review content will not be included in the public repository pending a clearer data-use assessment.

#### Phase 1 decision

The 2,250-review dataset is accepted as a candidate for further analytical assessment.

Its suitability for predictive modeling remains subject to Phase 2 data quality, text quality, language, class distribution, and sampling-bias investigation.

**Key deliverables:**
- `notebooks/01_dataset_acquisition.ipynb`
- `docs/data_source_and_dictionary.md`
- `data/raw/apple_app_store_ev_charging_reviews.csv` (local only)

## Phase 2 — Data Quality and Exploratory Analysis

**Objective:** Understand the dataset and determine its suitability for dissatisfaction prediction.

Analytical questions:
- What is the dataset's size and structure?
- What missing values and duplicates exist?
- How are ratings distributed?
- How long are customer reviews?
- What temporal and operator patterns are observable?
- Is the target class imbalanced?

Deliverables:
- EDA notebook.
- Data quality findings.
- Prediction-target definition.
- Modeling dataset decision.

Acceptance criteria:
- Data quality issues documented.
- Rating distribution inspected.
- Target definition justified.
- Modeling dataset approved.

## Phase 2 — Data Quality and Exploratory Analysis

**Estimated duration:** 2 working days

**Status:** Not Started

### Objective

Assess the quality, composition, and analytical suitability of the acquired EV charging mobile application review dataset before text preprocessing and predictive modeling.

### Analytical questions

1. Are review records complete, valid, and internally consistent?
2. Are there duplicate records or duplicate review content?
3. What is the distribution of ratings and candidate dissatisfaction labels?
4. How does review volume and rating distribution vary by application?
5. What are the characteristics of review titles and review text?
6. What is the distribution of review length?
7. What languages are represented?
8. What review periods and application versions are covered?
9. Are there systematic differences between applications that could affect model generalization?
10. Is the available sample sufficiently suitable for the planned binary classification task?

### Scope

**Included:**
- Dataset dimensions, columns, and data types.
- Missing-value and duplicate assessment.
- Review ID and text integrity checks.
- Rating and candidate-label distributions.
- Application-level comparisons.
- Review length and text characteristics.
- Language inspection.
- Review timestamp and application-version coverage.
- Sampling limitations and class imbalance.
- Final dataset feasibility assessment.

**Excluded:**
- Text preprocessing and normalization.
- TF-IDF feature engineering.
- Model training.
- Predictive performance evaluation.
- Topic modeling.

These belong to subsequent phases.

### Expected outputs

1. `notebooks/02_data_quality_and_eda.ipynb`
2. `docs/data_quality_findings.md`
3. Validated dataset-quality findings.
4. Final target-label decision.
5. Modeling dataset feasibility decision.

### Acceptance criteria

- Dataset integrity checks are completed.
- Duplicate and missing-value findings are documented.
- Rating and label distributions are validated.
- Text quality and language suitability are assessed.
- Temporal and application-level differences are documented.
- Sampling and class-imbalance risks are evaluated.
- A defensible decision is made on whether to proceed with the final 2,016 English-language binary observations.

### Documentation requirements

Record important validated findings in `docs/data_quality_findings.md`.

Keep the original raw dataset unchanged.

### Phase completion gate

Proceed to Phase 3 only after the dataset's quality and suitability for text preparation and binary dissatisfaction classification have been established.

### Phase 2 — Data Quality and Exploratory Analysis

**Status: Complete — Git commit and push confirmed.**

**Deliverables:**
- `notebooks/02_data_quality_and_eda.ipynb`
- `docs/data_quality_findings.md`

**Completed activities:**
- Independent raw dataset reload and schema validation.
- Missing-value, duplicate, and rating integrity assessment.
- Rating distribution and candidate target definition.
- Application-level satisfaction distribution analysis.
- Review text length, completeness, and duplicate-text assessment.
- Language detection with `langdetect` and `langid`, followed by manual adjudication of 40 flagged records.
- Review date coverage and monthly distribution analysis.
- App-version completeness and distribution analysis.
- Sampling limitations and final dataset feasibility assessment.

**Final dataset assessment:**
- Original records: 2,250.
- English-language reviews: 2,200.
- Confirmed non-English reviews: 17.
- Ambiguous reviews: 33.
- Final binary modeling population: 2,016.
  - Dissatisfied: 1,524 (75.60%).
  - Satisfied: 492 (24.40%).

**Key decisions:**
- Retain the original raw dataset unchanged.
- Exclude neutral ratings from binary classification.
- Exclude confirmed non-English and ambiguous reviews from the English-language modeling population.
- Use rating-derived satisfaction labels as proxies, not independent sentiment annotations.
- Preserve application identity, app version, and review date as metadata.
- Proceed with a baseline TF-IDF and Logistic Regression model.
- Acknowledge temporal sampling bias, class imbalance, and application-specific differences.

**Acceptance criteria:** Data quality assessment, language assessment, temporal and version coverage, sampling limitations, and modeling feasibility documented.

### Phase 3 — Text Preparation and Feature Engineering

**Status:** Complete — Git commit and push confirmed.

**Objective:** Prepare the validated English-language binary review population for NLP-based predictive modeling through conservative text normalization, reproducible dataset splitting, TF-IDF feature extraction, and feature validation.

#### Completed activities

1. Reproduced Phase 2 language detection and manual adjudication.
2. Established the English-language binary modeling population.
3. Combined review titles and review bodies.
4. Applied conservative text normalization.
5. Preserved negation, contractions, punctuation, numbers, and EV-related terminology.
6. Established a stratified 80/20 training and testing split.
7. Implemented TF-IDF feature extraction using unigrams and bigrams.
8. Inspected vocabulary coverage and validated feature matrices.

#### Final modeling population

| Metric | Result |
|---|---:|
| Original reviews | 2,250 |
| English-language reviews | 2,200 |
| English-language binary reviews | 2,016 |
| Dissatisfied | 1,524 |
| Satisfied | 492 |
| Dissatisfied proportion | 75.60% |
| Satisfied proportion | 24.40% |

#### Training and testing split

| Dataset | Total | Dissatisfied | Satisfied |
|---|---:|---:|---:|
| Training | 1,612 | 1,219 | 393 |
| Testing | 404 | 305 | 99 |
| **Total** | **2,016** | **1,524** | **492** |

Configuration:
- Test size: 20%.
- Stratification: enabled.
- Random state: 42.

#### TF-IDF configuration

| Parameter | Value |
|---|---|
| N-gram range | (1, 2) |
| Minimum document frequency | 2 |
| Maximum document frequency | 0.95 |
| Maximum features | None |
| Sublinear term frequency | True |
| Stopword removal | None |
| Lowercase | False (text normalized beforehand) |

The vectorizer was fitted exclusively on training data and subsequently applied to the test data.

#### Feature extraction results

| Metric | Training | Testing |
|---|---:|---:|
| Observations | 1,612 | 404 |
| Features | 10,820 | 10,820 |
| Non-zero entries | 93,393 | 20,944 |

Training matrix sparsity: 99.46%.

Feature validation confirmed consistent matrix dimensions, aligned labels, and no NaN or infinite values.

#### Key preprocessing decisions

- Preserve negation and contractions.
- Retain EV-related technical terminology.
- Avoid aggressive stemming and lemmatization.
- Do not indiscriminately remove stopwords.
- Do not apply arbitrary review-length filters.
- Preserve the original rating-derived target labels.
- Keep application identity and application version as metadata rather than initial text predictors.

#### Deliverables

- `notebooks/03_text_preparation_and_feature_engineering.ipynb`
- `docs/text_preparation_and_feature_engineering.md`

#### Acceptance criteria

- Final modeling population established.
- Language classification reproduced.
- Text preparation and normalization completed.
- Train/test split established reproducibly.
- TF-IDF feature extraction completed.
- Feature matrices validated.
- Preprocessing decisions and methodological limitations documented.

**Phase completion gate:** Technical work is complete. Formal closure requires documentation and notebook review, roadmap update, Git review, commit, and push.

## Phase 4 — Baseline Predictive Modeling

**Status:** Analytical work completed — formal Git closure pending.

### Initial baseline results

The mandatory TF-IDF + Logistic Regression baseline has been trained and evaluated using the Phase 3 training and testing datasets.

| Metric | Result |
|---|---:|
| Training observations | 1,612 |
| Testing observations | 404 |
| TF-IDF features | 10,820 |
| Accuracy | 0.9208 |
| Balanced accuracy | 0.8759 |
| Macro F1 | 0.8891 |
| Dissatisfied precision | 0.9333 |
| Dissatisfied recall | 0.9639 |
| Dissatisfied F1 | 0.9484 |
| PR-AUC | 0.9703 |
| Misclassified observations | 32 |

The model used balanced class weights and a default classification threshold of 0.50.

The initial evaluation, coefficient interpretation, and misclassification analysis have been completed.

Further threshold analysis and alternative-model experiments remain proposed activities, not completed work.

**Objective:** Establish a defensible classical NLP classification baseline.

Mandatory model:
- TF-IDF + Logistic Regression.

Analytical questions:
- How well can the model predict dissatisfaction?
- How does it compare with a simple reference baseline?
- Which errors occur most frequently?
- Which text features are associated with predictions?

Deliverables:
- Trained baseline.
- Evaluation metrics.
- Confusion matrix.
- Error analysis.
- Initial model findings.

Acceptance criteria:
- Baseline successfully trained.
- Evaluation completed.
- Errors inspected.
- Limitations documented.

### Phase 4 — Baseline Predictive Modeling: Completion Record

**Status:** Analytical work completed — formal Git closure pending.

**Completed deliverables:**
- `notebooks/04_baseline_predictive_modeling.ipynb`
- Updated Phase 4 modeling documentation and findings within the notebook.

**Modeling population:**
- Training observations: 1,612.
- Test observations: 404.
- Features: 10,820 TF-IDF features.
- Positive class: Dissatisfied (1).

**Baseline model: Logistic Regression**

Configuration:
- TF-IDF with unigram and bigram features.
- `min_df=2`, `max_df=0.95`.
- `sublinear_tf=True`.
- `class_weight="balanced"`.
- Classification threshold: 0.50.

**Cross-validated threshold analysis:**
- Five-fold stratified cross-validation.
- Evaluated thresholds from 0.30 to 0.70.
- Selected threshold: 0.50.
- At this threshold: precision 0.9210, recall 0.9664, F1 0.9432, and balanced accuracy 0.8547.
- Threshold selection prioritized dissatisfaction recall while maintaining strong F1.

**Alternative model: Linear SVM**

Cross-validated comparison:

| Metric | Logistic Regression | Linear SVM |
|---|---:|---:|
| Precision | 0.9210 | 0.9139 |
| Recall | 0.9664 | 0.9754 |
| F1 | 0.9432 | 0.9437 |
| Balanced accuracy | 0.8547 | 0.8452 |
| Average precision | 0.9706 | 0.9676 |

Logistic Regression was retained as the primary model because of its higher average precision and balanced accuracy, alongside probability-based threshold analysis. Linear SVM remained a useful challenger with slightly higher recall.

**Final held-out test evaluation — Logistic Regression:**

| Metric | Result |
|---|---:|
| Accuracy | 0.9208 |
| Balanced accuracy | 0.8759 |
| Macro F1 | 0.8891 |
| Dissatisfied precision | 0.9333 |
| Dissatisfied recall | 0.9639 |
| Dissatisfied F1 | 0.9484 |
| Average precision | 0.9703 |

Confusion matrix:

| Actual / Predicted | Satisfied | Dissatisfied |
|---|---:|---:|
| Satisfied | 78 | 21 |
| Dissatisfied | 11 | 294 |

**Key findings:**
- 372 of 404 test observations were correctly classified.
- Eleven dissatisfied reviews were missed.
- Twenty-one satisfied reviews were incorrectly flagged as dissatisfied.
- The model achieved 96.39% recall for rating-derived dissatisfaction on the held-out test set.
- Model performance is promising but must be interpreted within the dataset's sampling and labeling limitations.

**Important limitations:**
- The target is derived from customer ratings, not independent sentiment annotations.
- The sample consists of recent-oriented reviews from five applications in the U.S. App Store storefront.
- The results do not establish objective application quality or represent all EV charging customers.
- Model associations do not establish causal relationships.

**Phase 4 conclusion:**

The mandatory classical NLP baseline has been established, evaluated, compared with an alternative model, and tested on an untouched held-out test set. Logistic Regression is retained as the primary model.

The project can proceed to Phase 5, subject to its conditional scope and feasibility assessment.

## Phase 5 — Advanced NLP Model

**Objective:** Assess whether advanced NLP provides meaningful improvements.

Potential model:
- One suitable transformer model, such as DistilBERT.

Analytical questions:
- Does contextual modeling improve performance?
- Does it generalize?
- Is the improvement worth its computational cost?

Deliverables:
- Advanced model, if justified.
- Model comparison.
- Evaluation report.

Acceptance criteria:
- Comparison with classical baseline completed if implemented.
- Computational feasibility assessed.
- Decision documented.

This phase may be deferred if advanced modeling threatens the project deadline.


## Phase 5 — Advanced NLP Model

**Status: Complete — documentation prepared; Git closure pending.**

### Objective

Assess whether a pretrained transformer model provides meaningful improvement over the classical NLP baseline for rating-derived customer dissatisfaction classification.

### Completed activities

- Restored the original Phase 4 modeling population and train/test partition.
- Reconstructed the original language classification, manual overrides, and text normalization.
- Assessed DistilBERT token-length distribution.
- Selected a maximum sequence length of 256 tokens.
- Prepared PyTorch training, validation, and test datasets.
- Applied balanced class weights during training.
- Fine-tuned `distilbert-base-uncased` for up to three epochs on CPU.
- Selected the Epoch 2 checkpoint using validation Macro F1.
- Evaluated the selected checkpoint on the untouched held-out test set.
- Compared DistilBERT with the Phase 4 TF-IDF and Logistic Regression baseline using the same 404 test observations.
- Assessed computational feasibility and documented limitations.

### Training and validation results

| Metric | Result |
|---|---:|
| Selected checkpoint | Epoch 2 |
| Best validation Macro F1 | 0.9312 |
| Validation Accuracy | 0.9506 |
| Validation Balanced Accuracy | 0.9237 |
| Approximate training time | 28.35 minutes |

### Final held-out test results

| Metric | Logistic Regression | DistilBERT |
|---|---:|---:|
| Accuracy | 0.9208 | 0.9332 |
| Balanced Accuracy | 0.8759 | 0.8977 |
| Macro F1 | 0.8891 | 0.9074 |
| Average Precision | 0.9703 | 0.9744 |
| Dissatisfied Precision | 0.9333 | 0.9455 |
| Dissatisfied Recall | 0.9639 | 0.9672 |
| Dissatisfied F1 | 0.9484 | 0.9562 |
| Total errors | 32 | 27 |

### Model-selection decision

DistilBERT is retained as the primary predictive model because it outperformed Logistic Regression across all seven reported test metrics and reduced classification errors from 32 to 27.

Logistic Regression remains the lightweight baseline.

The measured improvement justifies retaining the transformer model despite its additional computational cost. No further model tuning is planned within this phase.

### Limitations

- The target is a rating-derived dissatisfaction proxy, not independently annotated sentiment.
- The sample is recent-review-oriented and not representative of all EV charging customers.
- The held-out test set is internal; independent external validation was not available.
- Statistical significance of the model performance differences has not been established.
- DistilBERT has higher computational requirements than the classical baseline.
- Predictive associations do not establish causality.

### Deliverables

- `notebooks/05_advanced_nlp_model.ipynb`
- `docs/advanced_nlp_model.md`
- Updated `docs/project_roadmap.md`

### Acceptance criteria

- [x] Advanced model trained successfully.
- [x] Validation-based checkpoint selection completed.
- [x] Final evaluation performed on the original held-out test set.
- [x] Comparison with the Phase 4 baseline completed on the same test observations.
- [x] Computational feasibility assessed.
- [x] Model-selection decision documented.
- [x] Limitations documented.

**Phase 5 conclusion:** Advanced NLP demonstrated a measurable improvement over the classical baseline. DistilBERT is selected as the primary predictive model.

**Next phase:** Phase 6 — Complaint and Topic Intelligence.


## Phase 6 — Complaint and Topic Intelligence

**Status: COMPLETE**

### Objectives
Identify recurring themes in EV charging application reviews and examine how these themes differ across rating groups, applications, and time periods.

### Completed work

- Reconstructed the English-language analysis population of 2,200 reviews.
- Conducted unigram and bigram frequency analysis.
- Calculated document prevalence across dissatisfied, neutral, and satisfied reviews.
- Identified distinctive vocabulary using differences in document prevalence.
- Constructed an LDA document-term matrix.
- Evaluated 5-, 7-, and 9-topic LDA models.
- Selected the seven-topic model based on thematic interpretability.
- Examined dominant-topic distributions and mean topic proportions.
- Reviewed representative documents and assigned interpretable topic labels.
- Compared topic proportions across rating groups and applications.
- Examined quarterly topic distributions, including dissatisfied-only analysis.
- Documented sampling limitations and business implications.

### Final analytical output

The seven interpreted topics are:

1. Charger availability and status reliability.
2. Charging network discovery and station coverage.
3. App updates and software performance.
4. Billing, pricing, and unexpected charges.
5. Account registration and customer support.
6. App usability and charging experience.
7. Payment integration and charging initiation.

### Deliverables

- `notebooks/06_complaint_and_topic_intelligence.ipynb`
- `docs/complaint_and_topic_intelligence.md`
- Updated `docs/project_roadmap.md`

### Acceptance criteria

- [x] Lexical frequency and document prevalence analysis completed.
- [x] Distinctive vocabulary comparison completed.
- [x] LDA candidate models evaluated.
- [x] Seven-topic model selected and interpreted.
- [x] Representative reviews inspected.
- [x] Rating-group and application-level comparisons completed.
- [x] Temporal analysis completed with sampling limitations documented.
- [x] Notebook findings documented.
- [x] Standalone analytical report created.
- [x] Business interpretation handoff established.

### Key limitations

- Topic proportions are descriptive, not statistically significant findings.
- Reviews are rating-labeled rather than independently sentiment-annotated.
- The sample is recent-review-oriented and uneven across applications and time.
- Topic assignments are probabilistic and may overlap.
- Findings do not establish causality or actual operational failure rates.

---

## Phase 7 — Business Interpretation

**Status: NEXT**

### Objective

Translate the analytical findings from Phases 4, 5, and 6 into business insights and actionable recommendations for EV charging application providers.

### Analytical scope

1. Synthesize predictive modeling and complaint-topic findings.
2. Identify the most important customer experience dimensions.
3. Distinguish cross-application themes from application-specific patterns.
4. Interpret the relationship between dissatisfaction predictions and complaint themes.
5. Develop evidence-based improvement opportunities.
6. Prioritize recommendations using customer impact, supporting evidence, and implementation feasibility.
7. Document business implications, limitations, and recommendations.

### Expected deliverables

- `notebooks/07_business_interpretation.ipynb`
- `docs/business_interpretation.md`
- Updated `docs/project_roadmap.md`

### Acceptance criteria

- [ ] Predictive modeling and topic analysis findings synthesized.
- [ ] Cross-application and application-specific insights distinguished.
- [ ] Key customer experience issues identified.
- [ ] Recommendations supported by analytical evidence.
- [ ] Recommendations prioritized using explicit criteria.
- [ ] Limitations and uncertainty documented.
- [ ] Notebook and standalone report completed.
- [ ] Roadmap updated and phase closure reviewed.

### Planned output

A business-oriented interpretation of the project findings, translating customer feedback patterns into prioritized product and operational improvement opportunities.

---

## Phase 8 — Streamlit Application and Portfolio Publication

**Status: PLANNED**

Develop a portfolio-facing application that communicates the project's analytical findings and demonstrates the practical application of NLP and predictive modeling.

Detailed implementation scope will be finalized after Phase 7.


## Phase 7 — Business Interpretation

**Objective:** Translate analytical and predictive findings into operational recommendations.

Analytical questions:
- Which problems deserve operational attention?
- What does the model contribute?
- What limitations affect the recommendations?

Deliverables:
- Business findings.
- Operational recommendations.
- Limitations and future work.

Acceptance criteria:
- Recommendations traceable to evidence.
- Model outputs distinguished from observed patterns.
- Limitations explicitly documented.

### Phase 7 — Business Interpretation

**Status:** Analytical work complete; final Git closure pending.

**Objective:** Translate predictive modeling and topic analysis findings into evidence-informed business insights and improvement recommendations for EV charging application providers.

**Completed activities:**
- Synthesized predictive modeling results from Phases 4 and 5.
- Assessed the seven customer experience dimensions identified in Phase 6.
- Compared customer experience patterns across five EV charging applications.
- Identified cross-application and application-specific investigation priorities.
- Developed strategic improvement opportunities.
- Prepared qualitative prioritization and implementation recommendations.
- Documented analytical conclusions, evidence traceability, and limitations.

**Deliverables:**
- `notebooks/07_business_interpretation.ipynb`
- `docs/business_interpretation.md`

**Key outcome:**

Payment integration and charging initiation (Topic 7) emerged as the most consistent dissatisfaction-associated theme across all five applications. Additional investigation areas include software performance, account access and customer support, billing transparency, charger information accuracy, and application usability.

**Remaining closure activities:**
- Final review of notebook and report.
- Verify roadmap and repository consistency.
- Review Git changes.
- Commit and push Phase 7 deliverables.

## Phase 8 — Streamlit Application and Portfolio Publication

**Objective:** Package the completed analysis into a lightweight application and professional GitHub portfolio.

Deliverables:
- Streamlit application.
- Final README.
- Requirements file.
- Final documentation.
- Application preview or link.
- GitHub publication.

Acceptance criteria:
- Application runs successfully.
- Key model and complaint findings are presented.
- Repository is reproducible.
- Documentation is complete.
- GitHub publication confirmed.

---

## Mandatory Phase Closure Protocol

Every phase must end with:

1. Validation.
2. Acceptance criteria review.
3. Documentation finalization.
4. Roadmap update.
5. Git review.
6. Commit.
7. Push to GitHub.
8. Confirmation of results.

A phase is not complete merely because code has been written or proposed.

## Scope Control

Essential deliverables take priority.

Optional:
- Transformer modeling.
- BERTopic.
- Aspect-based sentiment analysis.
- LLM-assisted summaries.
- Docker.
- AWS deployment.

Do not allow optional work to delay completion.

## Progress Log

| Phase | Status | Notes |
|---|---|---|
| 0 | Completed | Repository foundation and initial documentation established; GitHub push confirmed. |
| 1 | Completed | Apple App Store review dataset acquired, assessed, documented, committed, and pushed. |
| 2 | Completed | Data quality, language, temporal coverage, rating distribution, and modeling feasibility documented, committed, and pushed. |
| 3 | Work completed — Git closure pending | Text preparation, normalization, stratified split, TF-IDF extraction, and feature validation completed. Documentation created; final Git review and closure pending. |
| 4 | In Progress | Initial TF-IDF + Logistic Regression baseline trained and evaluated. Additional evaluation and formal documentation pending. |
| 5 | Not Started | Conditional advanced NLP modeling. |
| 6 | Not Started | Complaint and topic intelligence. |
| 7 | Not Started | Business interpretation. |
| 8 | Not Started | Streamlit application and portfolio publication.

---

**Document status:** Initial roadmap.
