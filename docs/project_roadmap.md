# Project 03 — Master Roadmap
## EV Charging Experience Intelligence

**Target duration:** 3 weeks / approximately 15 working days.
**Primary discipline:** Data Science.
**Primary focus:** NLP-based customer dissatisfaction prediction and complaint analysis.

---

## Phase Overview

| Phase | Description | Estimated Duration | Initial Status |
|---|---|---:|---|
| 0 | Project Initialization and Scope | 0.5 day | In Progress |
| 1 | Dataset Acquisition and Source Assessment | 1.5 days | Not Started |
| 2 | Data Quality and Exploratory Analysis | 2 days | Not Started |
| 3 | Text Preparation and Feature Engineering | 1.5 days | Not Started |
| 4 | Baseline Predictive Modeling | 2 days | Not Started |
| 5 | Advanced NLP Model | 2 days | Not Started |
| 6 | Complaint and Topic Intelligence | 1.5 days | Not Started |
| 7 | Business Interpretation | 1 day | Not Started |
| 8 | Streamlit Application and Portfolio Publication | 2 days | Not Started |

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

## Phase 3 — Text Preparation and Feature Engineering

**Objective:** Build a reproducible text preparation and feature engineering pipeline.

Analytical questions:
- Which text cleaning operations are necessary?
- Which records are unusable?
- How should duplicate reviews be handled?
- Which text features are appropriate?

Deliverables:
- Preprocessing pipeline.
- Prepared modeling dataset.
- Preprocessing documentation.

Acceptance criteria:
- Text quality validated.
- Cleaning decisions documented.
- Negation and meaningful language preserved.
- Train/test separation protected against leakage.

## Phase 4 — Baseline Predictive Modeling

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

## Phase 6 — Complaint and Topic Intelligence

**Objective:** Identify recurring customer complaint themes.

Potential methods:
- TF-IDF and n-gram analysis.
- LDA.
- BERTopic, if justified.
- Manual interpretation of representative reviews.

Analytical questions:
- What complaints recur?
- How do negative and positive reviews differ?
- Which operational dimensions receive negative feedback?
- Are there meaningful operator or temporal differences?

Deliverables:
- Topic analysis.
- Complaint findings.
- Representative reviews.
- Optional aspect analysis.

Acceptance criteria:
- Themes supported by actual reviews.
- Representative examples validated.
- Interpretations distinguished from ground truth.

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
| 0 | In Progress | Repository and foundational documentation being established |
| 1 | Not Started | Dataset access not yet investigated |
| 2 | Not Started | Awaiting validated dataset |
| 3 | Not Started | Awaiting EDA |
| 4 | Not Started | Mandatory baseline |
| 5 | Not Started | Conditional advanced modeling |
| 6 | Not Started | Complaint and topic analysis |
| 7 | Not Started | Business interpretation |
| 8 | Not Started | Application and publication |

---

**Document status:** Initial roadmap.
