# Complaint and Topic Intelligence

## 1. Overview

Phase 6 identifies recurring themes in customer reviews of five EV charging applications and examines how these themes relate to customer satisfaction and dissatisfaction.

The analysis uses lexical frequency analysis, document prevalence, distinctive vocabulary, and Latent Dirichlet Allocation (LDA) to identify recurring dimensions of the EV charging application experience.

### Analytical objectives

1. Identify recurring themes in customer reviews.
2. Compare themes across dissatisfied, neutral, and satisfied reviews.
3. Identify application-specific patterns.
4. Examine how topic distributions vary over time.
5. Translate text patterns into interpretable dimensions of customer experience.

## 2. Analytical Population

The analysis used 2,200 English-language reviews from five applications.

| Rating group | Rating | Reviews |
|---|---|---:|
| Dissatisfied | 1–2 stars | 1,524 |
| Neutral | 3 stars | 184 |
| Satisfied | 4–5 stars | 492 |
| **Total** | | **2,200** |

Review titles and bodies were combined and normalized using the conservative text-cleaning approach established in Phase 3.

The analysis retained application names and review dates as metadata. Raw review text remains local and is not included in this report.

## 3. Lexical Analysis

### 3.1 Frequent vocabulary

The lexical analysis used CountVectorizer with unigram and bigram features, preserving important negation terms.

The dissatisfied-review vocabulary frequently included:

- App functionality and reliability
- Charging and charger availability
- Account access
- Payment cards and transactions
- Customer service
- Charging sessions and initiation

Examples of distinctive bigrams included `doesn work`, `customer service`, `credit card`, and `not working`.

Satisfied reviews showed stronger associations with terms such as `great`, `easy`, `fast`, `love`, and `convenient`. Distinctive bigrams included `great app`, `easy use`, `fast charging`, and `charging stations`.

Neutral reviews more frequently emphasized requested features, updates, maps, payment methods, and mixed experiences.

### 3.2 Document prevalence

Document prevalence was calculated as the proportion of reviews within a rating group containing a particular term or phrase.

This provided a more meaningful comparison than raw term counts because the rating groups have different sample sizes.

The analysis showed that some vocabulary appears across multiple rating groups. For example, terms relating to charging stations and app functionality are not exclusive to negative reviews.

Consequently, individual terms should be interpreted in context rather than treated as standalone sentiment indicators.

### 3.3 Distinctive vocabulary

Distinctive vocabulary was evaluated using the difference in document prevalence between a target rating group and the remaining groups.

The results highlighted:

- **Dissatisfied:** Negation, account issues, payment difficulties, functionality problems, and customer service.
- **Neutral:** Feature requests, recent updates, maps, information, and payment options.
- **Satisfied:** Ease of use, speed, convenience, reliability, and positive app experiences.

These differences are descriptive and do not establish statistical significance or causality.

## 4. Topic Modeling

### 4.1 LDA corpus

A shared LDA corpus was constructed using all 2,200 English-language reviews.

The corpus used:
- Unigrams and bigrams
- Minimum document frequency of 5
- Maximum document frequency of 0.85
- Preserved negation terms
- Excluded application-brand tokens to reduce brand-specific topic artifacts

The resulting document-term matrix contained 2,200 reviews and 2,109 features.

### 4.2 Model comparison

Three candidate topic counts were evaluated: 5, 7, and 9.

| Number of topics | Perplexity |
|---:|---:|
| 5 | 905.01 |
| 7 | 935.13 |
| 9 | 951.48 |

The five-topic model achieved the lowest perplexity. However, its topics combined several distinct experience dimensions.

The seven-topic model provided more useful thematic separation, particularly around software updates, account access, billing, and payment integration.

The nine-topic model introduced additional overlap and mixed themes.

**The seven-topic model was selected based on interpretability rather than perplexity alone.**

### 4.3 Interpreted topics

| Topic | Theme | Main dimensions |
|---|---|---|
| 1 | Charger availability and status reliability | Live availability, inaccurate status information, broken or unavailable chargers |
| 2 | Charging network discovery and station coverage | Station locations, map information, network coverage, finding charging stations |
| 3 | App updates and software performance | Software bugs, slow performance, interface changes, broken features |
| 4 | Billing, pricing, and unexpected charges | Unauthorized charges, additional fees, parking charges, billing disputes |
| 5 | Account registration and customer support | Registration, authentication, account access, support responsiveness |
| 6 | App usability and charging experience | Ease of use, navigation, station information, general app usefulness |
| 7 | Payment integration and charging initiation | Payment methods, Apple Wallet, iOS integration, QR-code charging workflows |

The topics represent probabilistic vocabulary patterns. They are not mutually exclusive categories or independently verified operational failure classifications.

### 4.4 Dominant topic distribution

The distribution of dominant topics across the full English-language population was:

| Topic | Reviews | Share |
|---:|---:|---:|
| 1 | 443 | 20.14% |
| 2 | 153 | 6.95% |
| 3 | 250 | 11.36% |
| 4 | 317 | 14.41% |
| 5 | 341 | 15.50% |
| 6 | 364 | 16.55% |
| 7 | 332 | 15.09% |

Topic 1 had the largest dominant-topic share, while Topic 2 had the smallest.

These figures reflect each review's most probable topic. They should not be confused with mean topic proportions, where each review contributes to multiple topics.

## 5. Comparison Across Rating Groups

Mean topic proportions were calculated separately for dissatisfied, neutral, and satisfied reviews.

| Rating group | T1 | T2 | T3 | T4 | T5 | T6 | T7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dissatisfied | 16.23% | 7.31% | 13.17% | 15.47% | 17.86% | 12.71% | 17.25% |
| Neutral | 22.46% | 9.56% | 14.60% | 9.43% | 13.19% | 15.47% | 15.28% |
| Satisfied | 27.15% | 12.10% | 8.36% | 11.04% | 6.17% | 28.98% | 6.19% |

Key observations:

- Topics 5 and 7 were more prominent among dissatisfied reviews.
- Topic 4 was also more prominent among dissatisfied reviews.
- Topics 1, 2, and 6 were more prominent among satisfied reviews.
- Topic 3 showed greater representation among dissatisfied and neutral reviews than satisfied reviews.

These findings demonstrate why topic labels should not automatically be interpreted as negative sentiment. For example, charger availability and station discovery can be discussed positively or negatively depending on the customer's experience.

## 6. Application-Level Analysis

Application-level topic proportions revealed different experience profiles.

### Blink Charging

Topic 7, payment integration and charging initiation, was particularly prominent. Billing and pricing (Topic 4) was another notable dimension among dissatisfied reviews.

### ChargePoint

Topic 3, app updates and software performance, was the leading topic in both observed quarters. Account registration and customer support (Topic 5) was also prominent.

### EVgo

Topic 1, charger availability and status reliability, was prominent in several quarters. Billing and pricing (Topic 4) also appeared consistently.

### Electrify America

Topic 5, account registration and customer support, was prominent across several periods. Topic 4 became more prominent in later observations.

### PlugShare

Topic 6, app usability and charging experience, was prominent in the overall application profile. However, many quarterly dissatisfied-review samples were small.

These are descriptive profiles of the collected reviews, not rankings of application quality or verified operational failure rates.

## 7. Dissatisfied Versus Satisfied Patterns by Application

A comparison of mean topic proportions between dissatisfied and satisfied reviews identified several consistent patterns.

**Topic 7 — Payment integration and charging initiation**

Topic 7 had a higher proportion among dissatisfied reviews in all five applications:

| Application | Dissatisfied | Satisfied | Difference |
|---|---:|---:|---:|
| Blink Charging | 25.40% | 18.63% | +6.77 pp |
| ChargePoint | 15.37% | 6.55% | +8.82 pp |
| EVgo | 13.43% | 4.96% | +8.47 pp |
| Electrify America | 14.48% | 6.26% | +8.22 pp |
| PlugShare | 14.85% | 4.61% | +10.24 pp |

**Topic 6 — App usability and charging experience**

Topic 6 had a higher proportion among satisfied reviews in all five applications.

This suggests that positive experiences involving usability and general charging-app usefulness are an important part of customer satisfaction in the sample.

**Other application-level differences**

- Topic 5 was more prominent among dissatisfied reviews in four applications.
- Topic 3 showed a notable dissatisfied-review difference for ChargePoint.
- Topic 4 showed a notable dissatisfied-review difference for Blink Charging.

These differences are descriptive and have not been established as statistically significant.

## 8. Temporal Analysis

Quarterly analysis examined topic proportions over time, both across all reviews and within dissatisfied reviews.

Notable observations included:

- Blink Charging showed recurring prominence of Topic 7 in later quarters.
- ChargePoint showed Topic 3 as its leading topic in both available quarters.
- EVgo showed recurring prominence of Topic 1, although several quarterly samples were small.
- Electrify America showed prominent Topic 5 proportions during several periods, followed by increased representation of Topic 4 in later observations.
- PlugShare had limited quarterly dissatisfied-review sample sizes, restricting temporal interpretation.

### Sampling coverage

The dataset has uneven temporal coverage:

- ChargePoint appears only in 2026 Q3 and Q4.
- Blink Charging coverage begins in 2025.
- EVgo coverage begins in 2025.
- Electrify America and PlugShare have earlier observations.
- The final quarter of 2026 is incomplete because collection ended on December 1, 2026.

A minimum of 30 reviews was used as a screening threshold for quarterly comparisons. This is not a guarantee of statistical reliability.

The observed changes describe the composition of the collected reviews, not changes in actual customer complaint frequency or application performance.

## 9. Business Interpretation

The seven themes provide a framework for translating customer feedback into operational and product considerations.

| Experience dimension | Potential business consideration |
|---|---|
| Charger availability and status reliability | Improve the accuracy and timeliness of charger status and availability information |
| Network discovery and station coverage | Improve station discovery, map information, and location coverage |
| App updates and software performance | Strengthen release testing, regression testing, and performance monitoring |
| Billing, pricing, and unexpected charges | Improve pricing transparency, transaction accuracy, and dispute handling |
| Account registration and customer support | Simplify authentication and registration while improving support responsiveness |
| App usability and charging experience | Improve navigation, information clarity, and the overall user journey |
| Payment integration and charging initiation | Reduce payment friction and improve the reliability of charging initiation workflows |

These are potential areas for investigation and improvement, not proven root causes. Prioritization should also consider operational evidence, implementation cost, customer impact, and business feasibility.

## 10. Limitations

The findings must be interpreted in light of the following limitations:

1. **Sampling bias:** The dataset contains a fixed number of recent reviews per application and is not a random sample of all customer reviews.
2. **Uneven temporal coverage:** Applications have different starting dates and review counts across quarters.
3. **Rating-derived labels:** Dissatisfaction is inferred from star ratings rather than independently annotated customer sentiment.
4. **Class imbalance:** Dissatisfied reviews substantially outnumber neutral and satisfied reviews.
5. **Topic overlap:** LDA assigns probability distributions across topics; a review may represent several themes.
6. **Topic interpretation:** Topic labels were assigned through manual interpretation of model terms and representative reviews.
7. **Application differences:** Topic proportions may reflect differences in user populations, application features, review practices, and sampling coverage.
8. **No inferential testing:** Application-level and temporal differences are descriptive and have not been tested for statistical significance.
9. **No causal inference:** The analysis cannot establish that an application feature or operational issue caused a particular rating.
10. **Storefront limitation:** The U.S. App Store storefront does not establish that reviewers reside in the United States.

Raw review text and reviewer information are not included in this published report.

## 11. Conclusion

Phase 6 identified seven interpretable dimensions of the EV charging application experience and examined their relationship with customer ratings, application identity, and review timing.

The findings indicate that customer dissatisfaction spans multiple dimensions, including software performance, account access, payment integration, billing, customer support, and the reliability and discoverability of charging infrastructure.

The seven-topic LDA model was retained because it provides a useful level of thematic separation and interpretability for this dataset.

The analysis provides the foundation for Phase 7: **Business Interpretation**, where the identified themes will be translated into business implications, improvement priorities, and actionable recommendations.

BERTopic was not pursued because the existing LDA analysis provided interpretable themes for the current project scope.
