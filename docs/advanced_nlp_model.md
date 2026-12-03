
# Advanced NLP Model — DistilBERT

## 1. Overview

**Project:** EV Charging Experience Intelligence  
**Phase:** 5 — Advanced NLP Model  
**Notebook:** `notebooks/05_advanced_nlp_model.ipynb`  
**Primary model:** `distilbert-base-uncased`  
**Baseline model:** TF-IDF + Logistic Regression

### Objective

Evaluate whether contextual language representations from a pretrained transformer can improve customer dissatisfaction classification beyond the classical NLP baseline developed in Phase 4.

The experiment was designed as a controlled model comparison. Both models use the same original training and held-out test partition.

### Model-selection question

Does DistilBERT provide sufficient predictive improvement to justify its additional computational cost?

## 2. Modeling Population and Experimental Design

The experiment used the English-language binary classification population established in earlier phases.

| Dataset component | Records |
|---|---:|
| Original acquired reviews | 2,250 |
| English-language reviews | 2,200 |
| Binary English modeling population | 2,016 |
| Training partition | 1,612 |
| Held-out test partition | 404 |

Target definition:

- Dissatisfied (1): ratings of 1–2 stars.
- Satisfied (0): ratings of 4–5 stars.
- Neutral (3-star) reviews were excluded.

The binary target is derived from customer ratings. It is therefore a rating-based dissatisfaction proxy, not an independently annotated measure of sentiment or customer dissatisfaction.

### Training and validation split

The original Phase 4 training partition was divided into training and validation subsets using stratified sampling.

| Partition | Total | Satisfied | Dissatisfied |
|---|---:|---:|---:|
| Model training subset | 1,450 | 354 | 1,096 |
| Validation subset | 162 | 39 | 123 |
| Held-out test set | 404 | 99 | 305 |

The held-out test set was kept separate from model training and checkpoint selection.

## 3. Model Architecture and Configuration

The selected architecture was DistilBERT, using the pretrained `distilbert-base-uncased` checkpoint with a two-class classification head.

The classification labels were:

- Class 0: Satisfied
- Class 1: Dissatisfied

### Tokenization

Tokenizer: `distilbert-base-uncased`

The training review token-length assessment informed the maximum sequence length:

| Maximum length | Reviews exceeding limit |
|---:|---:|
| 128 | 9.06% |
| 192 | 3.60% |
| 256 | 1.36% |
| 384 | 0.31% |
| 512 | 0.19% |

A maximum sequence length of 256 tokens was selected to balance information retention and CPU training cost.

### Training configuration

| Parameter | Value |
|---|---|
| Pretrained model | `distilbert-base-uncased` |
| Maximum sequence length | 256 |
| Batch size | 8 |
| Optimizer | AdamW |
| Learning rate | 0.00002 |
| Weight decay | 0.01 |
| Loss function | Weighted Cross Entropy |
| Class weighting | Balanced |
| Maximum epochs | 3 |
| Early stopping patience | 2 |
| Gradient clipping | 1.0 |
| Checkpoint selection | Validation Macro F1 |
| Hardware | CPU |
| GPU acceleration | Not available |

Class weights were calculated using the training subset to address the imbalance between Satisfied and Dissatisfied observations.

## 4. Training Results and Checkpoint Selection

Three training epochs were completed.

| Epoch | Training Loss | Validation Loss | Validation Macro F1 |
|---|---:|---:|---:|
| 1 | 0.3781 | 0.2157 | 0.9219 |
| 2 | 0.2161 | 0.2804 | **0.9312** |
| 3 | 0.0973 | 0.3421 | 0.9156 |

Epoch 2 was selected as the best checkpoint because it achieved the highest validation Macro F1.

Training loss continued to decrease, while validation loss increased after Epoch 1. This indicates growing overfitting during training.

The selected checkpoint was restored before final evaluation.

Approximate total training time was 28.35 minutes on CPU.

## 5. Validation Evaluation

The selected checkpoint was evaluated on the 162-observation validation subset.

### Classification report

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Satisfied | 0.9189 | 0.8718 | 0.8947 | 39 |
| Dissatisfied | 0.9600 | 0.9756 | 0.9677 | 123 |
| Macro average | 0.9395 | 0.9237 | 0.9312 | 162 |
| Weighted average | 0.9501 | 0.9506 | 0.9502 | 162 |

### Overall metrics

| Metric | Result |
|---|---:|
| Accuracy | 0.9506 |
| Balanced Accuracy | 0.9237 |
| Macro F1 | 0.9312 |

### Confusion matrix

Rows represent actual classes; columns represent predicted classes.

| Actual / Predicted | Satisfied | Dissatisfied |
|---|---:|---:|
| Satisfied | 34 | 5 |
| Dissatisfied | 3 | 120 |

The model performed well on both classes. However, the validation set contained only 39 Satisfied observations, so class-level results should be interpreted with caution.

## 6. Final Held-Out Test Evaluation

The restored Epoch 2 checkpoint was evaluated on the original 404-observation held-out test set.

No additional training or threshold tuning was performed using test results.

### Classification report

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Satisfied | 0.8913 | 0.8283 | 0.8586 | 99 |
| Dissatisfied | 0.9455 | 0.9672 | 0.9562 | 305 |
| Macro average | 0.9184 | 0.8977 | 0.9074 | 404 |
| Weighted average | 0.9322 | 0.9332 | 0.9323 | 404 |

### Overall metrics

| Metric | Result |
|---|---:|
| Accuracy | 0.9332 |
| Balanced Accuracy | 0.8977 |
| Macro F1 | 0.9074 |
| Average Precision | 0.9744 |

Average Precision was calculated using the predicted probability for the Dissatisfied class.

### Confusion matrix

Rows represent actual classes; columns represent predicted classes.

| Actual / Predicted | Satisfied | Dissatisfied |
|---|---:|---:|
| Satisfied | 82 | 17 |
| Dissatisfied | 10 | 295 |

The model correctly classified 377 of 404 observations, resulting in 27 errors.

## 7. Comparison with the Phase 4 Baseline

The DistilBERT model was compared against the Phase 4 TF-IDF and Logistic Regression baseline using the same held-out test observations.

### Test-set performance comparison

| Metric | Logistic Regression | DistilBERT |
|---|---:|---:|
| Accuracy | 0.9208 | **0.9332** |
| Balanced Accuracy | 0.8759 | **0.8977** |
| Macro F1 | 0.8891 | **0.9074** |
| Average Precision | 0.9703 | **0.9744** |
| Dissatisfied Precision | 0.9333 | **0.9455** |
| Dissatisfied Recall | 0.9639 | **0.9672** |
| Dissatisfied F1 | 0.9484 | **0.9562** |
| Total classification errors | 32 | **27** |

### Confusion matrix comparison

| Outcome | Logistic Regression | DistilBERT |
|---|---:|---:|
| Satisfied correctly classified | 78 | 82 |
| Satisfied predicted as Dissatisfied | 21 | 17 |
| Dissatisfied correctly classified | 294 | 295 |
| Dissatisfied predicted as Satisfied | 11 | 10 |
| Total errors | 32 | 27 |

### Comparative interpretation

DistilBERT achieved higher values across all seven reported evaluation metrics.

The most notable improvements were:

- Macro F1 increased from 0.8891 to 0.9074.
- Balanced Accuracy increased from 0.8759 to 0.8977.
- Average Precision increased from 0.9703 to 0.9744.
- Total classification errors decreased from 32 to 27.

The improvement in Satisfied-class recognition is particularly relevant. DistilBERT correctly classified four more Satisfied reviews than Logistic Regression.

The improvement is measurable but not dramatic. Both models already demonstrate strong performance on this test sample.

These results do not establish statistical significance or guarantee superior performance on independent datasets.

## 8. Model Selection Decision

**Selected model: DistilBERT**

**Retained baseline: TF-IDF + Logistic Regression**

DistilBERT is selected as the primary predictive model because it demonstrated better held-out test performance across all seven reported metrics.

The decision also considers computational cost.

| Consideration | Logistic Regression | DistilBERT |
|---|---|---|
| Text representation | TF-IDF | Contextual transformer embeddings |
| Model complexity | Lower | Higher |
| Training resource requirement | Lower | Higher |
| CPU training time | Lightweight | Approximately 28.35 minutes for three epochs |
| Test Macro F1 | 0.8891 | 0.9074 |
| Test Balanced Accuracy | 0.8759 | 0.8977 |

For this project, the improvement justifies retaining DistilBERT as the primary model. Logistic Regression remains a useful lightweight benchmark and an easier model to interpret through its TF-IDF coefficients.

No further model tuning is recommended within Phase 5.

## 9. Limitations

### 9.1 Rating-derived target

The target represents a proxy derived from customer ratings. It does not constitute independent human annotation of dissatisfaction.

### 9.2 Dataset sampling

The dataset contains 2,250 reviews collected from five EV charging applications through the Apple App Store U.S. storefront. The collection is recent-review-oriented and is not a random or historically representative sample.

The U.S. storefront does not establish the reviewer's country of residence.

### 9.3 Class imbalance

The modeling population contains substantially more Dissatisfied than Satisfied observations. Balanced class weights were applied during training, but imbalance remains relevant when interpreting performance.

### 9.4 Limited external validation

Both models were evaluated on the same internal held-out test set. No independent external dataset was available to assess performance across other applications, periods, or review platforms.

### 9.5 Computational cost

DistilBERT required substantially more computational resources than Logistic Regression in the CPU-only environment.

### 9.6 Statistical uncertainty

The observed performance differences have not been subjected to a statistical significance test. They should be interpreted as empirical differences on this particular test sample.

### 9.7 Predictive interpretation

Predictions and learned associations do not establish causal relationships between application features, charging infrastructure, service reliability, and customer dissatisfaction.

## 10. Phase 5 Conclusion

The advanced NLP experiment demonstrated that DistilBERT improved dissatisfaction classification performance over the TF-IDF and Logistic Regression baseline on the project's held-out test set.

The selected model achieved:

- Test Accuracy: 0.9332
- Test Balanced Accuracy: 0.8977
- Test Macro F1: 0.9074
- Test Average Precision: 0.9744

Compared with Logistic Regression, DistilBERT improved all seven reported evaluation metrics and reduced classification errors from 32 to 27.

The measured improvement justifies retaining DistilBERT as the primary predictive model, with Logistic Regression preserved as the baseline.

**Phase 5 acceptance criteria are satisfied.**

The project proceeds to:

**Phase 6 — Complaint and Topic Intelligence**

The next phase will focus on identifying recurring customer complaint themes, validating representative review examples, and distinguishing observed complaint patterns from model predictions.
