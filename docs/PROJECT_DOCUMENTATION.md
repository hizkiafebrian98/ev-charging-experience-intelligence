# EV Charging Experience Intelligence

**NLP-Based Customer Dissatisfaction Prediction and Complaint Analysis**

An end-to-end Data Science project that applies Natural Language Processing (NLP), machine learning, and topic modeling to customer reviews of five U.S. EV charging applications.

The project investigates customer dissatisfaction, identifies recurring experience themes, compares review patterns across applications, and translates analytical findings into business investigation priorities.

---

## 1. Business Problem

Public EV charging experiences involve more than the physical charging infrastructure. Mobile applications also influence how customers discover stations, initiate charging sessions, manage payments, and resolve account or service issues.

Customer reviews provide an accessible source of feedback about these experiences, but manually interpreting large collections of reviews is difficult.

This project explores the following business question:

> Can customer reviews of EV charging mobile applications help identify recurring service problems, predict customer dissatisfaction, and prioritize improvements to the digital charging experience?

### Project Objectives

1. Acquire and assess publicly accessible EV charging application reviews.
2. Evaluate data quality and understand the review population.
3. Develop a reproducible text preprocessing and feature engineering pipeline.
4. Build and evaluate customer dissatisfaction classification models.
5. Identify recurring customer experience themes using topic modeling.
6. Compare complaint patterns across applications, rating groups, and review periods.
7. Translate analytical findings into actionable business investigation priorities.
8. Develop an interactive Streamlit application to communicate the results.

---

## 2. Dataset and Data Source

### Selected Data Source

Customer reviews were collected from the Apple App Store U.S. storefront using its publicly accessible RSS customer review endpoints.

Five EV charging applications were selected:

| Application | App ID |
|---|---:|
| ChargePoint | 356866743 |
| PlugShare | 421788217 |
| EVgo | 1281660968 |
| Electrify America | 1458030456 |
| Blink Charging | 1612678852 |

**Collection scope:** Up to nine RSS pages per application, standardized to 450 reviews per application.

**Total collected reviews:** 2,250.

The original acquisition target was a dataset described in the 2025 research paper *Understanding EV Charging Pain Points Through Deep Learning Analysis*. The original dataset was not obtained. Open Charge Map was also evaluated but did not provide sufficient review text for the intended NLP analysis.

### Dataset Characteristics

| Attribute | Description |
|---|---|
| Total collected reviews | 2,250 |
| Applications | 5 |
| English-language reviews | 2,200 |
| Binary modeling population | 2,016 |
| Dissatisfied reviews | 1,524 |
| Satisfied reviews | 492 |
| Review fields | Review ID, application, title, text, rating, date, version, and source metadata |

The predictive modeling population consists of English-language reviews assigned to the dissatisfied or satisfied classes. Neutral reviews are excluded from binary classification but retained in the broader complaint and topic analysis.

### Data Scope and Limitations

- The RSS collection is recent-review-oriented, not a random or historically representative sample.
- The U.S. storefront does not establish the reviewer's actual country of residence.
- Review coverage and date ranges differ across applications.
- RSS pagination is undocumented, and collection completeness cannot be guaranteed.
- Customer ratings are used as a proxy for satisfaction and do not independently verify the underlying experience.

Raw review data is excluded from the public repository. The repository contains analytical code, model artifacts, and aggregate outputs rather than raw review text or reviewer information.

See [`docs/data_source_and_dictionary.md`](data_source_and_dictionary.md) for the data source, collection methodology, and field definitions.

---

## 3. Methodology

The project follows a reproducible analytical workflow.

### Phase 1 â€” Dataset Acquisition and Source Assessment

- Evaluated potential public EV charging review sources.
- Assessed Open Charge Map as a potential text source.
- Acquired Apple App Store reviews for five applications.
- Standardized review records and documented collection limitations.

### Phase 2 â€” Data Quality and Exploratory Data Analysis

- Assessed missing values, duplicates, and data consistency.
- Reviewed language distribution and manually adjudicated ambiguous language detections.
- Examined review ratings, application coverage, and review dates.
- Defined the English-language modeling population and target classes.

### Phase 3 â€” Text Preparation and Feature Engineering

- Normalized review text.
- Combined review titles and review bodies for analysis.
- Created a stratified training and test split.
- Applied TF-IDF vectorization using unigrams and bigrams.
- Fitted the vectorizer on training data only to prevent data leakage.

### Phase 4 â€” Baseline Predictive Modeling

- Developed a Logistic Regression classifier.
- Applied class weighting to address class imbalance.
- Used stratified cross-validation and out-of-fold predictions for threshold assessment.
- Evaluated performance on a held-out test set.
- Compared the baseline with a Linear Support Vector Classifier.

### Phase 5 â€” Advanced NLP Modeling

- Fine-tuned `distilbert-base-uncased`.
- Used a validation set for model selection and early stopping.
- Evaluated the selected model on the same held-out test population as the baseline.
- Compared performance against Logistic Regression.

### Phase 6 â€” Complaint and Topic Intelligence

- Applied Latent Dirichlet Allocation (LDA).
- Selected seven topics based on interpretability.
- Examined topic prevalence and composition across rating groups and applications.
- Explored quarterly topic patterns while accounting for uneven sample coverage.

### Phase 7 â€” Business Interpretation

- Compared application-level topic profiles.
- Identified cross-application and application-specific investigation priorities.
- Developed improvement recommendations.
- Proposed operational monitoring indicators.
- Documented evidence limitations and analytical traceability.

### Phase 8 â€” Streamlit Application and Portfolio Publication

- Developed an interactive Streamlit dashboard.
- Integrated Logistic Regression and LDA inference.
- Presented model evaluation results and business recommendations.
- Prepared the project for public portfolio presentation.

---

## 4. Predictive Modeling Results

The classification target is derived from customer ratings. It represents review-based satisfaction classification, not independently verified customer or charging-station outcomes.

Both models were evaluated on the same held-out test set of 404 reviews.

### Model Performance

| Metric | Logistic Regression | DistilBERT |
|---|---:|---:|
| Accuracy | 92.08% | 93.32% |
| Balanced Accuracy | 87.59% | 89.77% |
| Macro F1 | 88.91% | 90.74% |
| Average Precision | 97.03% | 97.44% |
| Dissatisfaction Precision | 93.33% | 94.55% |
| Dissatisfaction Recall | 96.39% | 96.72% |
| Dissatisfaction F1 | 94.84% | 95.62% |
| Misclassified reviews | 32 | 27 |

### Model Interpretation

DistilBERT outperformed Logistic Regression across the reported evaluation metrics, although the improvement was relatively modest.

- DistilBERT achieved 93.32% accuracy and 90.74% macro F1.
- Dissatisfaction recall reached 96.72%.
- The number of misclassified test reviews decreased from 32 to 27.

DistilBERT is retained as the primary experimental model, while Logistic Regression provides a lightweight baseline.

**Deployment distinction:** The Streamlit application uses the saved Logistic Regression artifact for live dissatisfaction inference. DistilBERT is presented as an evaluated experimental model; its inference artifact is not included in the application.

---

## 5. Complaint and Topic Intelligence

LDA was used to identify seven recurring themes across 2,200 English-language reviews.

| Topic | Identified Theme |
|---|---|
| Topic 1 | Charger availability and status reliability |
| Topic 2 | Charging network discovery and station coverage |
| Topic 3 | App updates and software performance |
| Topic 4 | Billing, pricing, and unexpected charges |
| Topic 5 | Account registration and customer support |
| Topic 6 | App usability and charging experience |
| Topic 7 | Payment integration and charging initiation |

### Key Analytical Signals

- Topic 7 has a higher mean topic proportion among dissatisfied reviews in all five applications.
- Topic 6 has a higher mean topic proportion among satisfied reviews in all five applications.
- Topic 3 shows a notable dissatisfaction-associated difference for ChargePoint.
- Topic 5 is more prominent among dissatisfied reviews in four application comparisons.

These findings describe associations in the collected review sample. Topic proportions are probabilistic estimates and should not be interpreted as verified complaint incidence, operational failures, or causal relationships.

See [`docs/complaint_and_topic_intelligence.md`](complaint_and_topic_intelligence.md) for detailed topic findings.

---

## 6. Business Recommendations

The analysis translates review patterns into six improvement priorities:

1. **Payment integration and charging initiation** â€” investigate payment compatibility, transaction authorization, charging initiation, and error communication.
2. **Application reliability and release quality** â€” strengthen regression testing, crash monitoring, and post-release defect assessment.
3. **Account access and customer support** â€” review registration, authentication, account recovery, and support processes.
4. **Billing and pricing transparency** â€” improve pricing communication, transaction records, and billing dispute processes.
5. **Charger information and availability accuracy** â€” investigate status accuracy, availability updates, and information discrepancies.
6. **Usability and station discovery** â€” preserve effective navigation and improve station discovery and user task completion.

These are evidence-informed investigation priorities, not confirmed root causes or quantified financial opportunities.

The project also proposes operational monitoring indicators, including payment success rate, charging session initiation success, application crash rate, login success, billing dispute frequency, charger status accuracy, and station search success.

These indicators were proposed but not measured because the required operational telemetry and transaction data were unavailable.

See [`docs/business_interpretation.md`](business_interpretation.md) for the complete business analysis.

---

## 7. Interactive Streamlit Application

The dashboard communicates the analytical results through five sections:

| Section | Functionality |
|---|---|
| Overview | Project summary, key statistics, and overall topic distribution |
| Review Intelligence | Interactive review dissatisfaction prediction and topic inference |
| Complaint Intelligence | Topic composition by rating group, application, and quarter |
| Model Performance | Predictive model comparison, evaluation metrics, and confusion matrices |
| Business Insights | Application-specific priorities, recommendations, monitoring indicators, and limitations |

The application integrates the saved Logistic Regression and LDA model artifacts. Submitted review text is processed for inference and is not intentionally stored or logged by the application.

---

## 8. Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python 3.12 |
| Data processing | pandas, NumPy |
| Machine learning | scikit-learn |
| Advanced NLP | Hugging Face Transformers, PyTorch |
| Topic modeling | scikit-learn LDA |
| Feature engineering | TF-IDF, CountVectorizer |
| Visualization | Plotly, Matplotlib, Seaborn |
| Application | Streamlit |
| Model persistence | Joblib |
| Development | Jupyter Notebook, VS Code, Anaconda |
| Version control | Git, GitHub |

---

## 9. Repository Structure

```text
ev-charging-experience-intelligence/
â”‚
â”œâ”€â”€ app/
â”‚   â””â”€â”€ streamlit_app.py
â”‚
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ raw/                  # Local-only raw review data
â”‚   â””â”€â”€ processed/            # Aggregate analytical datasets
â”‚
â”œâ”€â”€ docs/
â”‚   â”œâ”€â”€ project_charter.md
â”‚   â”œâ”€â”€ project_roadmap.md
â”‚   â”œâ”€â”€ data_source_and_dictionary.md
â”‚   â”œâ”€â”€ data_quality_findings.md
â”‚   â”œâ”€â”€ text_preparation_and_feature_engineering.md
â”‚   â”œâ”€â”€ advanced_nlp_model.md
â”‚   â”œâ”€â”€ complaint_and_topic_intelligence.md
â”‚   â””â”€â”€ business_interpretation.md
â”‚
â”œâ”€â”€ models/
â”‚   â”œâ”€â”€ logistic_regression_model.joblib
â”‚   â””â”€â”€ lda_topic_model.joblib
â”‚
â”œâ”€â”€ notebooks/
â”‚   â”œâ”€â”€ 01_dataset_acquisition.ipynb
â”‚   â”œâ”€â”€ 02_data_quality_and_eda.ipynb
â”‚   â”œâ”€â”€ 03_text_preparation_and_feature_engineering.ipynb
â”‚   â”œâ”€â”€ 04_baseline_predictive_modeling.ipynb
â”‚   â”œâ”€â”€ 05_advanced_nlp_model.ipynb
â”‚   â”œâ”€â”€ 06_complaint_and_topic_intelligence.ipynb
â”‚   â””â”€â”€ 07_business_interpretation.ipynb
â”‚
â”œâ”€â”€ reports/
â”œâ”€â”€ src/
â”‚   â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ models/
â”‚   â””â”€â”€ preprocessing/
â”‚
â”œâ”€â”€ tests/
â”œâ”€â”€ .gitignore
â”œâ”€â”€ .gitattributes
â”œâ”€â”€ README.md
â””â”€â”€ requirements.txt
```

Raw review data is intentionally excluded from version control.

---

## 10. Local Setup and Execution

### Prerequisites

- Python 3.12
- Anaconda or another Python environment manager
- Git

### Clone the repository

```bash
git clone https://github.com/hizkiafebrian98/ev-charging-experience-intelligence.git

cd ev-charging-experience-intelligence
```

### Create and activate an environment

```bash
conda create -n ev-charging-env python=3.12
conda activate ev-charging-env
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the Streamlit application

```bash
streamlit run app/streamlit_app.py
```

The application requires the saved model artifacts under `models/` and aggregate datasets under `data/processed/`.

Raw review data is not required to run the published dashboard.

---

## 11. Limitations and Future Considerations

### Data limitations

- The review collection is limited to five selected applications.
- Recent-review-oriented collection does not represent the full historical review population.
- Application review counts and date coverage are uneven.
- The U.S. storefront does not establish reviewer residence.

### Modeling limitations

- Satisfaction labels are derived from ratings.
- Evaluation uses one held-out test split.
- No external validation or statistical significance testing was performed.
- Model performance may differ on other applications, platforms, or future reviews.

### Topic modeling limitations

- LDA topics are probabilistic and can overlap.
- Topic interpretation involves human judgment.
- Differences between rating groups and applications are descriptive, not statistically established.

### Business limitations

- No charger telemetry, uptime records, payment transaction data, application crash logs, support records, or financial data were available.
- Operational root causes and financial impact cannot be established from reviews alone.
- Proposed monitoring indicators require additional data sources.

---

## 12. Project Documentation

Detailed methodology, analytical decisions, and findings are available in the [`docs/`]() directory.

The notebooks provide the analytical workflow and reproducibility trail.

---

## 13. License and Data Attribution

The project uses publicly accessible Apple App Store customer review endpoints for research and portfolio analysis.

Raw review text and reviewer information are not included in the public repository. The public repository focuses on analytical code, model artifacts, documentation, and aggregate outputs.

Users should independently review the relevant platform terms and data-use requirements before reusing the source data.

---

**Project:** EV Charging Experience Intelligence  
**Focus:** Data Science Â· NLP Â· Machine Learning Â· Customer Experience Analytics  
**Author:** Independent Data Science Portfolio Project

