# EV Charging Experience Intelligence
### NLP-Based Customer Dissatisfaction Prediction and Complaint Analysis

[![Live App](https://img.shields.io/badge/Streamlit-Live_App-FF4B4B?logo=streamlit&logoColor=white)](https://ev-charging-experience-intelligence.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine_Learning-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![NLP](https://img.shields.io/badge/Focus-NLP%20%7C%20Text%20Analytics-0A7B83)]()

**[Explore the Live Application](https://ev-charging-experience-intelligence.streamlit.app/) · [View Technical Documentation](docs/PROJECT_DOCUMENTATION.md) · [View GitHub Repository](https://github.com/hizkiafebrian98/ev-charging-experience-intelligence)**

---

## Project Overview

How can EV charging operators use customer feedback to identify dissatisfaction, understand recurring service problems, and prioritize improvements to the digital charging experience?

This project applies **Natural Language Processing (NLP), machine learning, and topic modeling** to customer reviews of five electric vehicle charging applications. It combines dissatisfaction prediction with complaint intelligence to identify recurring customer experience themes and translate analytical findings into actionable business recommendations.

The project demonstrates an end-to-end Data Science workflow, from data acquisition and preparation to model evaluation, topic analysis, business interpretation, and interactive application deployment.

## Project at a Glance

| Metric | Result |
|---|---:|
| EV charging applications | 5 |
| Reviews collected | 2,250 |
| English reviews analyzed | 2,200 |
| Reviews used for binary prediction | 2,016 |
| Dissatisfied reviews in binary dataset | 1,524 |
| Customer experience topics identified | 7 |
| Predictive models evaluated | 2 |
| Interactive application pages | 5 |

**Applications analyzed:** ChargePoint, PlugShare, EVgo, Electrify America, and Blink Charging.

## Explore the Live Application

The Streamlit application brings the project's analytical outputs together in five sections:

1. **Overview** — Project-level metrics and a summary of customer experience themes.
2. **Review Intelligence** — Interactive review classification and topic inference.
3. **Complaint Intelligence** — Topic distributions and comparisons across applications, rating groups, and time periods.
4. **Model Performance** — Comparative evaluation of Logistic Regression and DistilBERT.
5. **Business Insights** — Cross-application findings, improvement priorities, and proposed monitoring indicators.

**[Launch EV Charging Experience Intelligence](https://ev-charging-experience-intelligence.streamlit.app/)**

## Application Preview

### 1. Executive Overview

![Executive Overview](reports/figures/app_screenshots/01_overview.png)

### 2. Review Intelligence

![Review Intelligence](reports/figures/app_screenshots/02_review_intelligence.png)

### 3. Complaint Intelligence

![Complaint Intelligence](reports/figures/app_screenshots/03_complaint_intelligence.png)

### 4. Model Performance

![Model Performance](reports/figures/app_screenshots/04_model_performance.png)

### 5. Business Insights

![Business Insights](reports/figures/app_screenshots/05_business_insights.png)

---

## Predictive Modeling

The primary prediction task is to classify customer reviews into rating-derived satisfaction categories using review text. Neutral reviews were excluded from the binary modeling task.

Two models were evaluated on the same held-out test set:

- **TF-IDF + Logistic Regression:** Classical NLP baseline and lightweight inference model.
- **DistilBERT:** Transformer-based benchmark for contextual text classification.

### Model Performance

| Evaluation Metric | Logistic Regression | DistilBERT |
|---|---:|---:|
| Accuracy | 92.08% | 93.32% |
| Balanced Accuracy | 87.59% | 89.77% |
| Macro F1 | 88.91% | 90.74% |
| Average Precision | 97.03% | 97.44% |
| Dissatisfied Precision | 93.33% | 94.55% |
| Dissatisfied Recall | 96.39% | 96.72% |
| Dissatisfied F1 | 94.84% | 95.62% |
| Test Errors | 32 | 27 |

DistilBERT achieved stronger results across the reported metrics, although the improvement over Logistic Regression was modest.

**Deployment decision:** Logistic Regression was selected for application inference because it offers a lightweight alternative with strong test performance. DistilBERT remains a comparative benchmark and is not loaded by the deployed application.

The model predicts a target derived from customer ratings. It does not independently verify customer sentiment, operational failures, or their root causes.

## Complaint and Topic Intelligence

Latent Dirichlet Allocation (LDA) was used to identify recurring customer experience themes across the collected reviews. Seven topics were selected based on interpretability.

| Topic | Identified Customer Experience Dimension |
|---|---|
| T1 | Charger availability and status reliability |
| T2 | Network discovery and station coverage |
| T3 | App updates and software performance |
| T4 | Billing, pricing, and unexpected charges |
| T5 | Account registration and customer support |
| T6 | App usability and charging experience |
| T7 | Payment integration and charging initiation |

### Key Cross-Application Findings

**Payment integration and charging initiation**

Topic 7 had a higher mean topic proportion among dissatisfied reviews than satisfied reviews across all five applications.

| Application | Dissatisfied | Satisfied | Difference |
|---|---:|---:|---:|
| Blink Charging | 25.40% | 18.63% | +6.77 pp |
| ChargePoint | 15.37% | 6.55% | +8.82 pp |
| EVgo | 13.43% | 4.96% | +8.47 pp |
| Electrify America | 14.48% | 6.26% | +8.22 pp |
| PlugShare | 14.85% | 4.61% | +10.24 pp |

This was the clearest consistent dissatisfaction-associated pattern across the applications.

**App usability and charging experience**

Topic 6 had a higher mean topic proportion among satisfied reviews than dissatisfied reviews across all five applications. This suggests that usability-related experiences also appear prominently in positive feedback.

These are descriptive topic-distribution differences, not statistical significance tests or proof of causal relationships.

## Business Recommendations

The analysis translates customer feedback patterns into improvement opportunities:

| Priority Area | Potential Improvement Direction |
|---|---|
| Payment and charging initiation | Review payment compatibility, transaction authorization, and charging-session initiation feedback |
| Charger availability and reliability | Improve the accuracy and timeliness of station status information |
| Billing and pricing transparency | Clarify pricing, transaction details, and unexpected charges |
| Account access and support | Reduce registration friction and improve customer assistance |
| Application performance | Monitor application stability, updates, and technical issues |
| Usability | Improve navigation and the overall charging journey |

Potential monitoring indicators include payment-related complaint share, charging-initiation complaint share, charger-status complaint share, billing-related complaint share, and application usability feedback.

These recommendations identify areas for further investigation; they do not establish verified operational defects or quantified financial impact.

## Methodology

The project follows an end-to-end analytical workflow:

1. **Data acquisition** — Collect customer reviews from Apple App Store U.S. storefront RSS feeds for five EV charging applications.
2. **Data quality and EDA** — Assess completeness, language, rating distribution, duplicates, and review characteristics.
3. **Text preparation** — Normalize review text and prepare the modeling dataset.
4. **Feature engineering** — Transform review text into TF-IDF features for the classical baseline.
5. **Predictive modeling** — Train and evaluate Logistic Regression and DistilBERT using a held-out test set.
6. **Complaint analysis** — Apply LDA topic modeling and interpret recurring customer experience dimensions.
7. **Business interpretation** — Compare topic distributions across applications and rating groups, then develop evidence-informed recommendations.
8. **Application deployment** — Integrate lightweight inference and analytical outputs into a public Streamlit application.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data manipulation | Pandas, NumPy |
| NLP and feature engineering | Text preprocessing, TF-IDF |
| Machine learning | Scikit-learn, Logistic Regression |
| Transformer modeling | DistilBERT, PyTorch |
| Topic modeling | Latent Dirichlet Allocation (LDA) |
| Visualization | Plotly |
| Application | Streamlit |
| Model persistence | Joblib |
| Development | Jupyter Notebook, VS Code |
| Version control | Git, GitHub |

## Dataset and Source

The project uses publicly accessible customer reviews collected through the **Apple App Store U.S. storefront RSS feeds**.

Applications included:

- ChargePoint
- PlugShare
- EVgo
- Electrify America
- Blink Charging

The original research dataset described in the 2025 paper *Understanding EV Charging Pain Points Through Deep Learning Analysis* was not available for direct acquisition within the project timeframe. The project therefore uses the App Store review dataset as an alternative source.

The collected reviews are recent-oriented RSS results, not a random or representative sample of all EV charging customers. The U.S. storefront does not establish reviewers' actual country of residence.

The raw review dataset is excluded from this public repository. The repository contains the processed aggregate datasets and model artifacts required by the application, without publishing raw review text or reviewer information.

## Repository Structure

```text
ev-charging-experience-intelligence/
│
├── app/
│   └── streamlit_app.py
│
├── data/
│   ├── raw/                  # Excluded from Git
│   └── processed/            # Aggregated analytical datasets
│
├── docs/
│   ├── PROJECT_DOCUMENTATION.md
│   ├── data_source_and_dictionary.md
│   ├── data_quality_findings.md
│   ├── text_preparation_and_feature_engineering.md
│   ├── advanced_nlp_model.md
│   ├── complaint_and_topic_intelligence.md
│   └── business_interpretation.md
│
├── models/
│   ├── logistic_regression_model.joblib
│   └── lda_topic_model.joblib
│
├── notebooks/
│   ├── 01_dataset_acquisition.ipynb
│   ├── 02_data_quality_and_eda.ipynb
│   ├── 03_text_preparation_and_feature_engineering.ipynb
│   ├── 04_baseline_predictive_modeling.ipynb
│   ├── 05_advanced_nlp_model.ipynb
│   ├── 06_complaint_and_topic_intelligence.ipynb
│   └── 07_business_interpretation.ipynb
│
├── reports/
│   └── figures/
│       └── app_screenshots/
│
├── src/
│   ├── data/
│   ├── models/
│   └── preprocessing/
│
├── tests/
├── .gitignore
├── requirements.txt
└── README.md
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/hizkiafebrian98/ev-charging-experience-intelligence.git
cd ev-charging-experience-intelligence
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
python -m streamlit run app/streamlit_app.py
```

The application will be available at `http://localhost:8501`.

## Limitations and Interpretation Notes

- The dataset consists of reviews collected from five applications, not the full population of EV charging customers.
- The U.S. Apple App Store storefront does not establish reviewers' actual country of residence.
- RSS collection is recent-oriented and may not represent the complete historical review population.
- The binary prediction target is derived from numerical ratings; it is not an independently annotated measure of sentiment.
- Neutral reviews are excluded from the binary classification task.
- Model evaluation uses a held-out test set from the collected dataset. External validation is required before operational use.
- DistilBERT's performance improvement over Logistic Regression is modest; no statistical significance test or external validation was conducted.
- LDA topics are probabilistic representations of recurring vocabulary. They are not mutually exclusive categories or verified service-failure classifications.
- Differences in topic proportions are descriptive and do not establish causality, operational complaint volumes, or financial impact.

## Technical Documentation

For the complete project methodology, analytical decisions, implementation details, and supporting documentation, see:

**[Project Technical Documentation](docs/PROJECT_DOCUMENTATION.md)**

## Author

**Hizkia Febrian Gultom**

Data Science Portfolio Project

[GitHub](https://github.com/hizkiafebrian98) · [Project Repository](https://github.com/hizkiafebrian98/ev-charging-experience-intelligence)

---

*This project is an independent portfolio project for analytical and educational purposes.*