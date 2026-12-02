# Project Charter
## EV Charging Experience Intelligence

**Project:** Project 03
**Discipline:** Data Science
**Domain:** Electric Vehicle Charging Infrastructure
**Primary Geography:** United States
**Primary Methods:** Natural Language Processing and Predictive Modeling
**Target Duration:** 3 weeks (approximately 15 working days)

---

## 1. Background

Public EV charging infrastructure is an important component of electric vehicle adoption.

Customer reviews provide qualitative information about charging experiences, service reliability, pricing, availability, and other operational dimensions.

Analyzing this feedback can help identify recurring customer problems and support more informed operational decisions.

## 2. Business Problem

EV charging operators need to understand customer dissatisfaction and identify recurring service problems.

Customer reviews may provide useful signals for predicting dissatisfaction and prioritizing service improvements.

## 3. Primary Business Question

Can customer reviews help EV charging operators predict customer dissatisfaction, identify recurring service problems, and prioritize operational improvements?

## 4. Project Objectives

1. Acquire and validate a suitable U.S. public EV charging review dataset.
2. Assess data quality and explore customer feedback.
3. Develop a reproducible text preprocessing pipeline.
4. Build a baseline dissatisfaction prediction model.
5. Evaluate predictive performance and model limitations.
6. Identify recurring customer complaints and topics.
7. Translate findings into operational recommendations.
8. Develop a lightweight Streamlit application.
9. Publish a reproducible and documented GitHub portfolio project.

## 5. Dataset Strategy

Primary target dataset:

U.S. public EV charging station reviews described in the 2025 study:

https://www.mdpi.com/2032-6653/16/11/606

Reported characteristics:
- 72,314 reviews.
- 3,161 charging stations.
- United States.
- Review period: 2013–2023.
- Public charging stations above 70 kW.

These are characteristics reported by the study, not independently verified characteristics of an acquired dataset.

Raw data access, source attribution, licensing, and permitted usage remain unverified.

Dataset acquisition has a maximum allocation of two working days.

If the selected dataset is inaccessible or unsuitable, a replacement must be assessed using the established dataset acceptance criteria.

## 6. Analytical Framework

### 6.1 Primary prediction task

Binary customer dissatisfaction classification.

Potential target:
- 1 = dissatisfied.
- 0 = not dissatisfied.

The final target definition will be determined after examining the actual rating distribution and data characteristics.

If rating-derived labels are used, the rating itself must not be included as a predictor.

### 6.2 Predictive modeling

Mandatory baseline:
- TF-IDF + Logistic Regression.

Optional models:
- TF-IDF + Linear SVM.
- Transformer-based classification, such as DistilBERT.

Advanced models must demonstrate meaningful analytical value and remain within the project timeline.

### 6.3 Complaint analysis

Explore recurring customer complaint themes, potentially including:
- Charging reliability.
- Charging speed.
- Station availability.
- Pricing.
- Payment problems.
- Customer support.
- Equipment condition.

These are exploratory hypotheses, not predetermined findings.

## 7. Essential Deliverables

1. Validated dataset and source documentation.
2. Data quality assessment.
3. Exploratory data analysis.
4. Text preprocessing pipeline.
5. Baseline predictive model.
6. Model evaluation and error analysis.
7. Complaint and topic analysis.
8. Business recommendations.
9. Streamlit application.
10. Professional README and GitHub repository.

## 8. Scope Exclusions

The project does not automatically include:
- PostgreSQL.
- Power BI.
- Large-scale web scraping.
- Complex database architecture.
- Multiple predictive targets.
- Multiple transformer architectures.
- Extensive unrelated statistical modeling.
- Cloud infrastructure or AWS deployment.

Optional techniques must not delay essential deliverables.

## 9. Technical Environment

Existing environment:
- Windows 11, 64-bit.
- Anaconda.
- Conda environment: tf-env.
- Python 3.12.16.
- VS Code.
- Jupyter Notebook / JupyterLab.
- Existing tf-env notebook kernel.

The existing environment must be reused. No environment recreation or unnecessary package installation is permitted.

## 10. Development and Quality Principles

- Preserve original raw data.
- Document transformations.
- Avoid target leakage.
- Fit preprocessing transformations on training data only where appropriate.
- Use defensible validation strategies.
- Evaluate precision, recall, F1-score, confusion matrix, and appropriate ranking metrics.
- Inspect model errors.
- Distinguish observed findings from hypotheses and recommendations.
- Document limitations and assumptions.
- Maintain reproducibility.

## 11. Timeline

Target completion: 3 weeks (approximately 15 working days).

Dataset acquisition deadline: 2 working days.

The eight-phase execution roadmap is maintained in `project_roadmap.md`.

## 12. Success Criteria

The project should demonstrate:
- A defensible dataset acquisition process.
- Reproducible data preparation.
- A properly evaluated dissatisfaction classifier.
- Meaningful customer complaint analysis.
- Evidence-based business recommendations.
- A functional lightweight application.
- Professional technical documentation.
- A reproducible GitHub repository.

A complete and defensible baseline model takes priority over unfinished advanced techniques.

## 13. Current Limitations and Open Decisions

- Raw dataset access has not been verified.
- Dataset licensing and redistribution permissions have not been verified.
- Final prediction-target thresholds depend on the acquired data.
- GPU availability has not been established.
- Advanced NLP methods remain conditional.

---

**Document status:** Initial project charter.
