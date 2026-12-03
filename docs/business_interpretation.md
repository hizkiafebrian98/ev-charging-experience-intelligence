# Business Interpretation and Improvement Recommendations

## EV Charging Experience Intelligence

## 1. Executive Summary

This report translates the findings from predictive modeling and complaint analysis into business insights for five U.S. EV charging applications: Blink Charging, ChargePoint, EVgo, Electrify America, and PlugShare.

The analysis combines rating-derived dissatisfaction prediction with topic modeling to identify recurring customer experience dimensions, compare application-level patterns, and develop evidence-informed improvement opportunities.

The strongest consistent cross-application finding concerns **payment integration and charging initiation**. This topic has a higher mean topic proportion among dissatisfied reviews than satisfied reviews across all five applications.

Other areas warranting investigation include application reliability, account access and customer support, billing and pricing transparency, charger availability information, and application usability.

The findings provide a basis for prioritizing further investigation. They do not establish verified operational defects, root causes, or financial impact.

## 2. Business Question and Analytical Approach

### 2.1 Business Question

How can EV charging application providers use customer reviews to identify dissatisfaction drivers, understand recurring customer experience problems, and prioritize improvements to the digital charging experience?

### 2.2 Analytical Approach

The business interpretation combines three analytical perspectives:

1. **Predictive modeling:** Estimates rating-derived dissatisfaction from review text.
2. **Topic analysis:** Identifies recurring customer experience dimensions discussed in reviews.
3. **Application-level comparison:** Examines how topic distributions differ across applications and rating groups.

These perspectives are complementary. Predictive modeling identifies patterns associated with dissatisfaction, while topic analysis provides context about the experiences discussed by customers.

### 2.3 Applications Analyzed

- Blink Charging
- ChargePoint
- EVgo
- Electrify America
- PlugShare

The analysis uses English-language reviews collected from the U.S. Apple App Store storefront. The storefront does not establish reviewers' actual country of residence.

## 3. Predictive Modeling Findings

Two models were evaluated on the same held-out test set: Logistic Regression and DistilBERT.

### 3.1 Model Comparison

| Metric | Logistic Regression | DistilBERT |
|---|---:|---:|
| Accuracy | 0.9208 | 0.9332 |
| Balanced accuracy | 0.8759 | 0.8977 |
| Macro F1 | 0.8891 | 0.9074 |
| Average precision | 0.9703 | 0.9744 |
| Dissatisfied precision | 0.9333 | 0.9455 |
| Dissatisfied recall | 0.9639 | 0.9672 |
| Dissatisfied F1 | 0.9484 | 0.9562 |
| Test errors | 32 | 27 |

DistilBERT performed better across all reported metrics, reducing the number of test errors by five compared with Logistic Regression.

The improvement was modest. DistilBERT was retained as the primary model, while Logistic Regression provides a computationally lighter baseline.

### 3.2 Business Interpretation

The results demonstrate that review text contains patterns that can help identify rating-derived dissatisfaction.

In a practical application, a similar model could support the screening and categorization of incoming customer feedback. It could help providers identify reviews that warrant further investigation.

However, the model predicts a target derived from customer ratings. It does not independently establish customer sentiment, verify service failures, or identify operational root causes.

The evaluation also uses one held-out split from the collected dataset. External validation and additional monitoring would be necessary before operational deployment.

## 4. Customer Experience Dimensions

Phase 6 identified seven recurring topics.

| Topic | Experience dimension | Business relevance |
|---|---|---|
| T1 | Charger availability and status reliability | Accuracy of charger availability and operational status information |
| T2 | Network discovery and station coverage | Finding charging locations and understanding station coverage |
| T3 | App updates and software performance | Application stability, updates, and technical performance |
| T4 | Billing, pricing, and unexpected charges | Transaction transparency and pricing clarity |
| T5 | Account registration and customer support | Account access, registration, and assistance |
| T6 | App usability and charging experience | Navigation, usability, and general application interactions |
| T7 | Payment integration and charging initiation | Payment compatibility and the process of starting a charging session |

Topics are probabilistic representations of recurring vocabulary. They are not mutually exclusive categories, verified failure types, or direct measurements of service quality.

## 5. Cross-Application Findings

### 5.1 Payment Integration and Charging Initiation

Topic 7 has a higher mean topic proportion among dissatisfied reviews in every application.

| Application | Dissatisfied | Satisfied | Difference |
|---|---:|---:|---:|
| Blink Charging | 25.40% | 18.63% | +6.77 pp |
| ChargePoint | 15.37% | 6.55% | +8.82 pp |
| EVgo | 13.43% | 4.96% | +8.47 pp |
| Electrify America | 14.48% | 6.26% | +8.22 pp |
| PlugShare | 14.85% | 4.61% | +10.24 pp |

This is the clearest consistent dissatisfaction-associated pattern across the five applications.

A charging application must support a smooth transition from locating a charging station to initiating a charging session. Payment compatibility, transaction authorization, and clear feedback during charging initiation are therefore important areas for further investigation.

Potential improvement areas include:
- Payment method compatibility.
- Payment authorization and transaction handling.
- Charging initiation workflows.
- Error messages and recovery instructions.
- Transaction confirmation and status communication.

### 5.2 Application Reliability and Software Performance

Topic 3 is more prominent among dissatisfied reviews overall. It is particularly notable in ChargePoint, where its mean topic proportion is 10.07 percentage points higher among dissatisfied reviews than satisfied reviews.

This suggests that software performance and application updates deserve investigation.

Potential improvement areas include:
- Regression testing before application releases.
- Crash and performance monitoring.
- Compatibility testing.
- Post-release defect monitoring.
- Incident communication and resolution.

### 5.3 Account Registration and Customer Support

Topic 5 is more prominent among dissatisfied reviews overall and shows a higher mean proportion among dissatisfied reviews in four applications.

The differences between dissatisfied and satisfied reviews are particularly notable in Electrify America, EVgo, and PlugShare. ChargePoint's proportions are nearly equal between the two rating groups.

Potential improvement areas include:
- Registration and authentication workflows.
- Account recovery.
- Support accessibility.
- Support response and resolution processes.

### 5.4 Billing and Pricing Transparency

Topic 4 is more prominent among dissatisfied reviews overall and is notable in Blink Charging and Electrify America.

Potential improvement areas include:
- Clear pricing before charging begins.
- Transparent transaction receipts.
- Explanations of applicable fees.
- Accessible transaction history.
- Billing dispute resolution.

### 5.5 Charger Information and Availability

Topic 1 is prominent in several application profiles, particularly EVgo. However, its mean topic proportion is higher among satisfied reviews than dissatisfied reviews in the overall rating-group comparison.

This means charger availability and status information should be considered an important customer experience dimension, but the current evidence does not establish it as a consistent dissatisfaction driver.

Potential improvement areas include:
- Charger status accuracy.
- Timely availability updates.
- Clear communication about unavailable stations.
- Consistency between reported and actual station information.

### 5.6 Usability and Charging Experience

Topic 6 has a higher mean topic proportion among satisfied reviews in all five applications.

This is a consistent satisfaction-associated pattern.

Providers should therefore consider how to preserve and improve useful application interactions, including navigation, station discovery, and access to charging information.

## 6. Application-Level Business Insights

The application profiles suggest different areas for further investigation.

| Application | Main investigation priority | Secondary priority |
|---|---|---|
| Blink Charging | Payment integration and charging initiation | Billing and pricing |
| ChargePoint | App updates and software performance | Account access and support |
| EVgo | Charger availability and status reliability | Billing and payment integration |
| Electrify America | Account registration and customer support | Billing and pricing |
| PlugShare | Usability and station discovery | Payment integration and charging initiation |

### 6.1 Blink Charging

Topic 7 is prominent among dissatisfied reviews, with a difference of +6.77 percentage points compared with satisfied reviews. Topic 4 is another notable dimension.

Payment integration, charging initiation, and billing transparency are appropriate areas for further investigation.

### 6.2 ChargePoint

Topic 3 is the leading topic in the available application profile and has a +10.07 percentage-point difference between dissatisfied and satisfied reviews.

Software reliability, application updates, and account access deserve particular attention.

### 6.3 EVgo

Topic 1 is prominent in the overall application profile. Topic 7 has a +8.47 percentage-point difference between dissatisfied and satisfied reviews, while Topic 5 also shows a notable dissatisfaction-associated difference.

Charger information accuracy, payment integration, and account-related workflows are potential investigation areas.

### 6.4 Electrify America

Topic 5 is prominent in the application profile and has a +16.72 percentage-point difference between dissatisfied and satisfied reviews. Topic 4 and Topic 7 also show dissatisfaction-associated patterns.

Account access, customer support, billing transparency, and payment integration are relevant improvement areas.

### 6.5 PlugShare

Topic 6 is prominent in the application profile and is more strongly represented among satisfied reviews. Topic 7 has a +10.24 percentage-point difference between dissatisfied and satisfied reviews.

Usability and station discovery should be preserved and improved, while payment integration and charging initiation warrant further investigation.

These profiles are investigation priorities, not definitive rankings of application quality or verified operational weaknesses.

## 7. Prioritized Improvement Recommendations

The recommendations below use a qualitative assessment of dissatisfaction association, cross-application consistency, business actionability, and evidence limitations.

They do not represent quantified financial impact, implementation cost, or expected return on investment.

| Priority | Recommendation | Supporting evidence | Scope |
|---|---|---|---|
| 1 | Improve payment integration and charging initiation | Topic 7 has a higher mean proportion among dissatisfied reviews in all five applications | Cross-application |
| 2 | Improve application reliability and release quality | Topic 3 is more prominent among dissatisfied reviews overall and particularly notable in ChargePoint | Cross-application, with application-specific emphasis |
| 3 | Improve account access and customer support | Topic 5 is more prominent among dissatisfied reviews overall and in four application comparisons | Cross-application, with application-specific emphasis |
| 4 | Improve billing and pricing transparency | Topic 4 is more prominent among dissatisfied reviews overall and notable in Blink Charging and Electrify America | Cross-application, with application-specific emphasis |
| 5 | Improve charger information and availability accuracy | Topic 1 is prominent in several application profiles, particularly EVgo | Application-specific emphasis |
| 6 | Preserve and improve usability and station discovery | Topic 6 is more prominent among satisfied reviews in all five applications | Cross-application |

### 7.1 Recommended Monitoring Indicators

The following indicators could help providers evaluate improvements using operational and product data.

| Improvement area | Suggested indicators |
|---|---|
| Payment and charging initiation | Payment transaction success rate; charging session initiation success rate; related complaint frequency |
| Software reliability | Application crash rate; application error rate; post-release defect reports |
| Account access and support | Login success rate; account recovery completion rate; support response and resolution time |
| Billing transparency | Billing dispute frequency; transaction correction frequency; unexpected charge complaints |
| Charger information | Charger status accuracy; availability update latency; reported-versus-actual discrepancies |
| Usability and discovery | Station search success rate; task completion rate; usability-related complaint frequency |

These indicators are proposed monitoring measures. They were not calculated in this project.

### 7.2 Continuous Improvement Framework

A provider could apply the following cycle:

1. **Diagnose:** Combine customer review intelligence with operational data.
2. **Validate:** Determine whether reported experiences correspond to measurable product or service problems.
3. **Prioritize:** Evaluate confirmed issues using operational severity, customer impact, implementation effort, and business objectives.
4. **Implement:** Develop and release targeted improvements.
5. **Monitor:** Track operational indicators and subsequent customer feedback.
6. **Reassess:** Repeat review analysis to identify changes in customer experience themes.

## 8. Evidence Limitations

The conclusions must be interpreted within the scope of the dataset and methodology.

### 8.1 Sampling Limitations

- The dataset contains 2,250 reviews collected from five applications using a fixed nine-page sampling scope per application.
- The RSS collection is recent-review-oriented and is not a random or historically representative sample.
- Application coverage and review date ranges differ.
- The final quarter is partial.
- The U.S. storefront does not establish reviewers' actual country of residence.

### 8.2 Modeling Limitations

- The target is derived from customer ratings, which serve as a proxy for satisfaction and dissatisfaction.
- The model does not independently verify sentiment or operational service failures.
- Evaluation used a single held-out test split.
- No external validation or statistical significance testing was conducted.

### 8.3 Topic Analysis Limitations

- LDA topics are probabilistic representations of recurring vocabulary.
- Topics are not mutually exclusive or verified root causes.
- Topic proportion comparisons are descriptive and were not tested for statistical significance.
- Application-level sample sizes and rating-group distributions differ.
- Some quarterly samples are too small to support confident temporal interpretation.

### 8.4 Operational and Business Limitations

The project does not include:
- Application telemetry or crash logs.
- Payment transaction records.
- Charger uptime or physical infrastructure performance.
- Customer support records.
- Financial impact or revenue information.
- Implementation cost or feasibility assessments.

Consequently, the analysis cannot establish operational severity, quantify business impact, or determine the financial return of proposed improvements.

## 9. Conclusion

Customer review intelligence can provide a useful supplementary source of evidence for understanding the digital EV charging experience.

By combining dissatisfaction prediction with topic modeling and application-level comparisons, this project identifies recurring customer experience dimensions and translates them into evidence-informed investigation priorities.

Payment integration and charging initiation provide the strongest consistent dissatisfaction-associated signal across the five applications. Other opportunities vary by provider, particularly software performance, account access, billing transparency, charger information, and usability.

The findings can guide further product investigation, operational validation, and customer experience improvement.

The project's contribution is an analytical framework for translating customer review data into actionable business hypotheses. Confirming operational root causes and measuring the effectiveness of improvements require additional operational data and post-implementation evaluation.