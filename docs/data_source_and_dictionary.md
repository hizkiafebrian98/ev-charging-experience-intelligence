# Data Source and Data Dictionary

## 1. Project Information

**Project:** EV Charging App Experience Intelligence: NLP-Based Customer Dissatisfaction Prediction and Complaint Analysis

**Phase:** Phase 1 — Dataset Acquisition and Source Assessment

**Dataset:** Apple App Store Customer Reviews

**Acquisition date:** December 3, 2026

**Primary source:** Apple App Store U.S. storefront public customer-review RSS feeds

**Local dataset path:** `data/raw/apple_app_store_ev_charging_reviews.csv`

**Dataset format:** CSV

## 2. Dataset Objective

The dataset contains publicly accessible customer reviews of five EV charging mobile applications.

The purpose is to investigate whether customer review text can help identify recurring problems in the digital EV charging experience and predict customer dissatisfaction.

The analysis focuses on:
- Customer dissatisfaction classification.
- Recurring complaints and service-related issues.
- Differences in customer feedback across applications.
- Operational and product improvement opportunities.

The unit of analysis is an individual App Store customer review.

## 3. Data Sources and Acquisition Methodology

### 3.1 App Discovery

Applications were identified using Apple's public iTunes Search API.

The following five applications were selected based on their relevance to EV charging services.

| Application | Developer | Apple App ID | Bundle ID |
|---|---|---:|---|
| ChargePoint® | ChargePoint, Inc. | 356866743 | com.coulomb.ChargePoint |
| PlugShare: Charging Stations | Recargo, Inc. | 421788217 | com.xatori.plugshare |
| EVgo - Find a Fast EV Charger | EVgo | 1281660968 | com.driivz.mobile.EVgo |
| Electrify America | Electrify America LLC | 1458030456 | com.ea.evowner |
| Blink Charging Mobile App | Blink Network, LLC | 1612678852 | com.blinknetwork.mobile2 |

Only the selected application IDs were used during review acquisition.

### 3.2 Review Retrieval

Customer reviews were retrieved through the public Apple customer-review RSS endpoint.

URL pattern:

`https://itunes.apple.com/us/rss/customerreviews/page={page}/id={app_id}/sortby=mostrecent/json`

Acquisition parameters:
- Storefront: US
- Sort order: Most recent
- Pages retrieved: 1–9
- Reviews per page: 50
- Applications: 5

Each application contributed 450 reviews.

The total initial dataset contains 2,250 reviews.

### 3.3 Pagination Validation

Pagination was tested before full acquisition.

Findings:
- Pages 1–9 returned 50 reviews per page for all five applications.
- No duplicate review IDs were detected across the consolidated dataset.
- Page 10 returned inconsistent results across applications.
- Page 11 returned HTTP 400 errors for four applications and an empty response for PlugShare.

**Acquisition decision:** Pages 1–9 were selected for all applications to maintain a consistent collection scope.

The RSS endpoint is not documented in the Apple Search API documentation. Its availability and pagination behavior should therefore be treated as observed behavior rather than a guaranteed API contract.

## 4. Dataset Composition

### 4.1 Record Distribution

| Application | Review Count | Percentage |
|---|---:|---:|
| ChargePoint | 450 | 20% |
| PlugShare | 450 | 20% |
| EVgo | 450 | 20% |
| Electrify America | 450 | 20% |
| Blink Charging | 450 | 20% |
| **Total** | **2,250** | **100%** |

### 4.2 Rating Distribution

| Rating | Review Count | Percentage |
|---|---:|---:|
| 1 star | 1,315 | 58.4% |
| 2 stars | 232 | 10.3% |
| 3 stars | 186 | 8.3% |
| 4 stars | 98 | 4.4% |
| 5 stars | 419 | 18.6% |
| **Total** | **2,250** | **100%** |

### 4.3 Candidate Target Definition

The proposed binary classification target is derived from the original star rating.

| Original Rating | Target Label | Treatment |
|---|---|---|
| 1–2 stars | Dissatisfied | Retain |
| 3 stars | Neutral | Exclude from initial binary modeling |
| 4–5 stars | Satisfied | Retain |

Candidate modeling distribution:

| Target | Review Count | Percentage |
|---|---:|---:|
| Dissatisfied | 1,547 | 75.0% |
| Satisfied | 517 | 25.0% |
| **Total** | **2,064** | **100%** |

The original dataset retains all 2,250 reviews, including neutral reviews.

**Leakage prevention:** The original rating is used only to derive the target label. It must not be included as a predictor in the classification model.

## 5. Data Dictionary

The raw dataset contains 11 columns.

| Column | Data Type | Description |
|---|---|---|
| `review_id` | String | Original Apple customer-review identifier |
| `app_name` | String | Name of the EV charging application |
| `app_id` | Integer | Apple application identifier |
| `review_title` | String | Customer-provided review title |
| `review_text` | String | Full customer review text |
| `rating` | Integer | Original App Store rating, from 1 to 5 |
| `review_date` | String / Timestamp | Timestamp obtained from the RSS `updated` field |
| `app_version` | String | Application version associated with the review |
| `storefront` | String | App Store storefront identifier; US |
| `source_page` | Integer | RSS pagination number, from 1 to 9 |
| `source_url` | String | Original RSS endpoint used to retrieve the review |

### Field Notes

- `review_id` is used for record identification and duplicate detection.
- `app_name` enables application-level comparison and stratified analysis.
- `review_title` and `review_text` are the primary textual inputs for NLP.
- `rating` is retained for target construction and descriptive analysis.
- `review_date` reflects the RSS `updated` timestamp. It should not automatically be interpreted as the original review submission date.
- `app_version` may help investigate whether feedback differs across application versions.
- `storefront` identifies the storefront through which reviews were retrieved. It does not establish the reviewer's country of residence.
- `source_page` and `source_url` support acquisition traceability.

Reviewer names and profile information were intentionally excluded from the acquired dataset.

## 6. Data Quality and Validation

The consolidated dataset passed the following validation checks:

| Validation | Result |
|---|---|
| Total records | 2,250 |
| Expected columns | 11 |
| Unique review IDs | 2,250 |
| Duplicate review IDs | 0 |
| Applications represented | 5 |
| Reviews per application | 450 |
| Pages per application | 9 |
| Reviews per page | 50 |
| Missing values | 0 |
| Ratings within 1–5 | Passed |
| CSV reload validation | Passed |

The dataset was reloaded from disk and validated independently of the original in-memory review objects.

### Local Storage

`data/raw/apple_app_store_ev_charging_reviews.csv`

The raw dataset is excluded from Git through the following `.gitignore` rule:

`/data/raw/`

Git verification confirmed that the raw CSV is not tracked.

## 7. Dataset Limitations and Risks

### 7.1 Storefront Representation

The dataset was retrieved from the U.S. App Store storefront.

This does not establish that all reviewers are U.S. residents or that the dataset represents the entire U.S. EV charging customer population.

### 7.2 Sampling Bias

The dataset represents reviews accessible through the selected RSS pages, sorted by most recent.

It is not a random sample of all historical reviews or all users of the applications.

Customers who choose to publish reviews may differ from customers who do not.

### 7.3 Different Review Periods

The five applications have substantially different review date ranges across the same number of retrieved pages.

Consequently, application-level comparisons may also reflect differences in the periods covered.

Review timestamps must be retained and considered during exploratory analysis.

### 7.4 Class Imbalance

The candidate binary modeling dataset contains approximately 75% dissatisfied and 25% satisfied reviews.

Model evaluation should therefore include precision, recall, F1-score, and confusion matrices rather than relying exclusively on accuracy.

### 7.5 Application Identity Effects

Rating distributions differ considerably across the five applications.

A combined NLP model may learn application-specific vocabulary or characteristics rather than generalizable dissatisfaction patterns.

Application-level performance should be examined during model evaluation.

### 7.6 Language

English-language suitability has not yet been independently verified across the full dataset.

Language distribution and unexpected non-English records should be assessed during Phase 2.

### 7.7 Source and Data-Use Limitations

The customer-review RSS endpoint used for acquisition is publicly accessible but is not documented as a customer-review retrieval endpoint in Apple's published iTunes Search API documentation.

Apple separately documents an App Store Connect customer-review API for retrieving reviews associated with an app managed through App Store Connect.

Public accessibility should not be interpreted as unrestricted permission to redistribute review content.

**Project handling decision:**
- Keep raw review data in local storage.
- Do not publish raw review text or reviewer information in the public GitHub repository.
- Publish acquisition methodology, code, data dictionary, and appropriately aggregated analytical results.
- Reassess applicable source terms and data-use requirements before any redistribution.

## 8. Source References

1. Apple iTunes Search API: https://performance-partners.apple.com/search-api
2. Apple Developer Documentation — Customer Reviews: https://developer.apple.com/documentation/appstoreconnectapi/customer-reviews
3. Apple App Store — About Ratings and Reviews: https://apps.apple.com/us/iphone/story/id1744610452

## 9. Phase 1 Feasibility Decision

**Decision: Dataset accepted for private analytical development.**

The selected dataset provides:
- Five relevant EV charging applications.
- 2,250 customer reviews.
- Consistent initial acquisition volume across applications.
- Unique review identifiers.
- Complete review text and rating fields in the acquired sample.
- A feasible candidate binary classification target.
- Sufficient metadata for application-level and temporal analysis.

The dataset is suitable for proceeding to Phase 2 — Data Quality and Exploratory Data Analysis.

Further data quality assessment, language validation, text inspection, and analytical suitability checks remain necessary before predictive modeling.