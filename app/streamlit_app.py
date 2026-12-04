
from pathlib import Path
import sys

import plotly.express as px
import streamlit as st
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data.load_dashboard_data import load_dashboard_data
from src.models.predict import predict_review
from src.models.topic_predict import predict_topic


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="EV Charging Experience Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# GLOBAL STYLING
# ============================================================

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* Typography
       Do not override Streamlit's Material Symbols icon font. */
    html,
    body,
    .stApp,
    .stApp p,
    .stApp label,
    .stApp input,
    .stApp textarea,
    .stApp button {
        font-family: 'Inter', sans-serif !important;
    }

    h1, h2, h3, h4 {
        font-family: 'Inter', sans-serif !important;
        letter-spacing: -0.5px;
    }

    h1 {
        color: #14283D !important;
        font-weight: 750 !important;
        letter-spacing: -1.2px;
    }

    h2, h3 {
        color: #20384F !important;
        font-weight: 650 !important;
    }

    p {
        color: #506174;
    }

    /* Main canvas */
    .stApp {
        background-color: #F4F7FA;
        color: #1D2D3D;
    }

    .block-container {
        max-width: 1450px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #14283D;
    }

    section[data-testid="stSidebar"] * {
        color: #E7EEF5 !important;
    }

    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #AFC0D0 !important;
    }

    /* Sidebar navigation buttons */
    section[data-testid="stSidebar"] div[data-testid="stButton"] {
        margin-bottom: 3px;
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button {
        width: 100%;
        min-height: 40px;
        height: 40px;
        padding: 0 12px;
        border-radius: 7px;
        display: flex !important;
        justify-content: flex-start !important;
        align-items: center !important;
        text-align: left !important;
        font-size: 0.84rem;
        font-weight: 550;
        transition: all 0.15s ease;
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] > button > div {
        width: 100%;
        display: flex !important;
        justify-content: flex-start !important;
        align-items: center !important;
        gap: 10px;
    }

    section[data-testid="stSidebar"] div[data-testid="stButton"] button p {
        text-align: left !important;
        margin: 0 !important;
        flex: 1;
    }

    /* Active navigation item */
    section[data-testid="stSidebar"] button[kind="primary"] {
        background-color: #168F91;
        border: 1px solid #168F91;
        color: #FFFFFF !important;
    }

    section[data-testid="stSidebar"] button[kind="primary"]:hover {
        background-color: #117F81;
        border-color: #117F81;
    }

    /* Inactive navigation items */
    section[data-testid="stSidebar"] button[kind="secondary"] {
        background-color: transparent;
        border: 1px solid transparent;
        color: #D5E0E9 !important;
    }

    section[data-testid="stSidebar"] button[kind="secondary"]:hover {
        background-color: #203B54;
        border-color: #496176;
        color: #FFFFFF !important;
    }

    /* KPI cards */
    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E2E9EF;
        border-left: 4px solid #168F91;
        padding: 20px 20px 16px 20px;
        border-radius: 10px;
        box-shadow: 0 3px 12px rgba(20, 40, 61, 0.045);
    }

    [data-testid="stMetricLabel"] {
        color: #64778A !important;
        font-size: 0.83rem !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricValue"] {
        color: #14283D !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 750 !important;
        letter-spacing: -1px;
    }

    /* Separators */
    hr {
        border-color: #DFE6EC;
        margin-top: 1.8rem;
        margin-bottom: 1.8rem;
    }

    /* Informational messages */
    [data-testid="stAlert"] {
        background-color: #E8F4F2;
        border: 1px solid #C9E5DF;
        border-radius: 9px;
        color: #254E50;
    }

    /* Chart containers */
    [data-testid="stPlotlyChart"] {
        background: #FFFFFF;
        border: 1px solid #E2E9EF;
        border-radius: 10px;
        padding: 12px;
    }

    /* Captions */
    [data-testid="stCaptionContainer"] p {
        color: #7A8998;
        font-size: 0.78rem;
    }

    /* Prediction result cards */
    .result-card {
        background: #FFFFFF;
        border: 1px solid #E2E9EF;
        border-radius: 10px;
        padding: 20px;
        height: 100%;
    }

    .result-label {
        color: #64778A;
        font-size: 0.82rem;
        font-weight: 600;
        margin-bottom: 8px;
    }

    .result-value {
        color: #14283D;
        font-size: 1.55rem;
        font-weight: 750;
        letter-spacing: -0.7px;
    }

    .result-detail {
        color: #7A8998;
        font-size: 0.8rem;
        margin-top: 5px;
    }

    /* Privacy notice */
    .privacy-note {
        background: #EDF3F7;
        border: 1px solid #DCE6ED;
        border-radius: 9px;
        padding: 13px 16px;
        color: #52677A;
        font-size: 0.83rem;
    }
    
    /* Review analyzer submit button */
    div[data-testid="stFormSubmitButton"] > button {
        background-color: #168F91 !important;
        border: 1px solid #168F91 !important;
        color: #FFFFFF !important;
        font-weight: 650 !important;
        border-radius: 8px !important;
        min-height: 42px;
        transition: background-color 0.15s ease;
    }

    div[data-testid="stFormSubmitButton"] > button p,
    div[data-testid="stFormSubmitButton"] > button span {
        color: #FFFFFF !important;
    }

    div[data-testid="stFormSubmitButton"] > button:hover {
        background-color: #117F81 !important;
        border-color: #117F81 !important;
        color: #FFFFFF !important;
    }

    div[data-testid="stFormSubmitButton"] > button:focus {
        box-shadow: 0 0 0 2px #F4F7FA, 0 0 0 4px #168F91 !important;
    }
    
    /* Multiselect selected tags */
    [data-testid="stMultiSelect"] span[data-baseweb="tag"] {
        background-color: #168F91 !important;
        border-color: #168F91 !important;
        color: #FFFFFF !important;
    }

    [data-testid="stMultiSelect"] span[data-baseweb="tag"] span {
        color: #FFFFFF !important;
    }

    /* Selectbox and multiselect focus borders */
    [data-testid="stSelectbox"] [data-baseweb="select"]:focus-within,
    [data-testid="stMultiSelect"] [data-baseweb="select"]:focus-within {
        border-color: #168F91 !important;
        box-shadow: 0 0 0 1px #168F91 !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# DATA LOADING
# ============================================================

@st.cache_data
def get_dashboard_data():
    return load_dashboard_data()


# ============================================================
# SHARED PAGE COMPONENTS
# ============================================================

def render_page_title(title, subtitle):
    st.title(title)
    st.markdown(subtitle)


# ============================================================
# PAGE 01 — OVERVIEW
# ============================================================

def render_overview(datasets):
    distribution = datasets["topic_distribution"]
    app_data = datasets["topic_by_app"]

    total_reviews = int(distribution["review_count"].sum())
    total_apps = int(app_data["app_name"].nunique())
    total_topics = int(distribution["topic"].nunique())

    dissatisfied = int(
        datasets["topic_by_rating"].loc[
            datasets["topic_by_rating"]["rating_group"] == "Dissatisfied",
            "review_count",
        ].iloc[0]
    )

    dissatisfied_share = dissatisfied / total_reviews * 100

    st.markdown(
        """
        <h1 style="display:flex; align-items:center; gap:14px;">
            <svg xmlns="http://www.w3.org/2000/svg"
                width="34" height="34"
                viewBox="0 0 24 24"
                fill="none"
                stroke="#168F91"
                stroke-width="1.8"
                stroke-linecap="round"
                stroke-linejoin="round">
                <path d="M13 2 3 14h7l-1 8 12-14h-7l-1-6Z"/>
            </svg>
            EV Charging Experience Intelligence
        </h1>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        **NLP-Based Customer Dissatisfaction Prediction and Complaint Analysis**

        This project analyzes customer reviews of five U.S. EV charging
        applications to identify recurring experience issues, assess
        dissatisfaction patterns, and explore opportunities for service
        improvement.
        """
    )

    st.divider()
    st.subheader("Project at a Glance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("English Reviews", f"{total_reviews:,}")
    col2.metric("Dissatisfied Reviews", f"{dissatisfied:,}")
    col3.metric("Dissatisfied Share", f"{dissatisfied_share:.1f}%")
    col4.metric("Applications Analyzed", f"{total_apps}")

    st.caption(
        f"Analysis includes {total_topics} probabilistic complaint topics "
        "across the five selected applications."
    )

    st.divider()
    st.subheader("What Are Customers Discussing?")

    chart_data = distribution.sort_values(
        "percentage",
        ascending=True,
    )

    fig = px.bar(
        chart_data,
        x="percentage",
        y="topic_name",
        orientation="h",
        text=chart_data["percentage"].map(
            lambda x: f"{x:.1f}%"
        ),
        labels={
            "percentage": "Share of reviews (%)",
            "topic_name": "Complaint topic",
        },
        hover_data={
            "review_count": True,
            "percentage": ":.2f",
        },
    )

    fig.update_traces(
        marker_color="#168F91",
        marker_line_width=0,
        textposition="outside",
        cliponaxis=False,
    )

    fig.update_layout(
        height=470,
        xaxis_range=[
            0,
            float(chart_data["percentage"].max()) * 1.25,
        ],
        yaxis_title=None,
        margin=dict(l=10, r=30, t=20, b=20),
        template="plotly_white",
        font=dict(
            family="Inter, sans-serif",
            color="#405469",
            size=12,
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.caption(
        "Percentages represent the distribution of dominant LDA topic "
        "assignments across 2,200 English-language reviews. Each review "
        "is assigned to its highest-probability topic for this chart."
    )

    st.divider()
    st.subheader("Analytical Approach")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            **Predictive modeling**

            - Logistic Regression as a lightweight baseline.
            - DistilBERT as the advanced NLP model.
            - Customer dissatisfaction inferred from review ratings.
            - Model evaluation on a held-out test set.
            """
        )

    with col2:
        st.markdown(
            """
            **Complaint intelligence**

            - Seven-topic Latent Dirichlet Allocation (LDA).
            - Topic prevalence by rating group and application.
            - Quarterly topic composition analysis.
            - Business interpretation and improvement priorities.
            """
        )

    st.info(
        "Interpretation note: App Store reviews are a recent-review-oriented "
        "sample, not a representative survey of all EV charging customers. "
        "Topic assignments are probabilistic, and observed patterns do not "
        "establish operational causality or actual service failure rates."
    )

    st.caption(
        "Data source: Apple App Store U.S. storefront customer reviews. "
        "Analysis population: English-language reviews."
    )


# ============================================================
# PAGE 02 — REVIEW INTELLIGENCE
# ============================================================

def render_review_intelligence():
    render_page_title(
        "Review Intelligence",
        """
        Analyze an EV charging app review using the project's trained
        dissatisfaction classifier and seven-topic LDA model.
        """,
    )

    st.info(
        "This analyzer applies models trained on historical App Store reviews. "
        "Its predictions are model estimates, not verified assessments of "
        "actual charging-station operations."
    )

    with st.form("review_analyzer_form"):
        review_title = st.text_input(
            "Review title",
            placeholder="e.g. Payment issues with the application",
            max_chars=200,
        )

        review_text = st.text_area(
            "Review text",
            placeholder=(
                "Describe your experience with the EV charging application..."
            ),
            height=180,
            max_chars=10000,
        )

        submitted = st.form_submit_button(
            "Analyze review",
            type="primary",
            icon=":material/search:",
            use_container_width=True,
        )

    if not submitted:
        st.markdown(
            """
            <div class="privacy-note">
                <strong>Input privacy:</strong> Submitted text is processed
                in memory for prediction. This application does not
                intentionally save or log the review text.
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.caption(
            "For more informative results, provide a descriptive review "
            "rather than a very short phrase."
        )
        return

    if not review_title.strip() and not review_text.strip():
        st.warning("Please enter a review title or review text.")
        return

    try:
        with st.spinner(
            "Processing review with NLP models...",
            show_time=True,
        ):
            sentiment_result = predict_review(
                review_text=review_text,
                review_title=review_title,
            )

            topic_result = predict_topic(
                review_text=review_text,
                review_title=review_title,
            )
        
    except ValueError as exc:
        st.warning(str(exc))
        return

    except FileNotFoundError as exc:
        st.error(f"Required model artifact not found: {exc}")
        return

    except Exception as exc:
        st.error(
            "The review could not be analyzed. "
            f"Technical detail: {exc}"
        )
        return

    # Sentiment prediction
    st.divider()
    st.subheader("Dissatisfaction Prediction")

    is_dissatisfied = (
        sentiment_result["predicted_class"] == 1
    )

    prediction_color = (
        "#B54747" if is_dissatisfied else "#168F91"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">
                    Predicted classification
                </div>
                <div class="result-value"
                    style="color:{prediction_color};">
                    {sentiment_result["predicted_label"]}
                </div>
                <div class="result-detail">
                    Decision threshold:
                    {sentiment_result["threshold"]:.0%}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.metric(
            "Dissatisfaction probability",
            f'{sentiment_result["dissatisfaction_probability"]:.1%}',
        )

        st.progress(
            sentiment_result["dissatisfaction_probability"]
        )

    with col3:
        st.metric(
            "Satisfaction probability",
            f'{sentiment_result["satisfaction_probability"]:.1%}',
        )

        st.progress(
            sentiment_result["satisfaction_probability"]
        )

    st.caption(
        "The predicted classification uses the saved Logistic Regression "
        "decision threshold. Probabilities express model estimates, not "
        "certainty about the reviewer's actual experience."
    )

    # Topic analysis
    st.divider()
    st.subheader("Complaint Topic Analysis")

    dominant_topic = topic_result["dominant_topic"]
    dominant_name = topic_result["dominant_topic_name"]
    dominant_probability = (
        topic_result["dominant_topic_probability"]
    )

    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-label">
                Highest-probability topic · Topic {dominant_topic}
            </div>
            <div class="result-value">
                {dominant_name}
            </div>
            <div class="result-detail">
                Topic probability: {dominant_probability:.1%}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    topic_data = [
        {
            "Topic": f"Topic {number}",
            "Topic name": values["topic_name"],
            "Probability": values["probability"] * 100,
        }
        for number, values in topic_result[
            "topic_probabilities"
        ].items()
    ]

    topic_data = sorted(
        topic_data,
        key=lambda item: item["Probability"],
        reverse=True,
    )

    topic_fig = px.bar(
        topic_data,
        x="Probability",
        y="Topic name",
        orientation="h",
        text=[
            f'{item["Probability"]:.1f}%'
            for item in topic_data
        ],
        labels={
            "Probability": "Topic probability (%)",
            "Topic name": "",
        },
    )

    topic_fig.update_traces(
        marker_color="#168F91",
        marker_line_width=0,
        textposition="outside",
        cliponaxis=False,
        hovertemplate=(
            "%{y}<br>"
            "Probability: %{x:.2f}%"
            "<extra></extra>"
        ),
    )

    topic_fig.update_layout(
        height=430,
        xaxis_range=[
            0,
            max(
                item["Probability"]
                for item in topic_data
            ) * 1.25,
        ],
        yaxis=dict(autorange="reversed"),
        margin=dict(l=10, r=30, t=20, b=20),
        template="plotly_white",
        font=dict(
            family="Inter, sans-serif",
            color="#405469",
            size=12,
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        showlegend=False,
    )

    st.plotly_chart(
        topic_fig,
        use_container_width=True,
    )

    st.caption(
        "LDA topics are probabilistic and can overlap. The highest-probability "
        "topic is not necessarily the only theme present in a review. "
        "Probabilities may not sum to 100% after display rounding."
    )

    st.markdown(
        """
        <div class="privacy-note">
            <strong>Privacy reminder:</strong> Review text is used only for
            the current inference request. Do not submit personal,
            confidential, or identifying information.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# PAGE 03 — COMPLAINT INTELLIGENCE
# ============================================================

def render_complaint_intelligence(datasets):

    topic_names = {
        "topic_1": "Charger availability and status reliability",
        "topic_2": "Charging network discovery and station coverage",
        "topic_3": "App updates and software performance",
        "topic_4": "Billing, pricing, and unexpected charges",
        "topic_5": "Account registration and customer support",
        "topic_6": "App usability and charging experience",
        "topic_7": "Payment integration and charging initiation",
    }

    topic_columns = list(topic_names.keys())

    rating_order = [
        "Dissatisfied",
        "Neutral",
        "Satisfied",
    ]

    app_order = [
        "Blink Charging",
        "ChargePoint",
        "EVgo",
        "Electrify America",
        "PlugShare",
    ]

    def format_topic_data(data):
        result = data.copy()
        for column in topic_columns:
            result[column] = result[column] * 100
        return result

    st.title("Complaint Intelligence")

    st.markdown(
        """
        Explore recurring customer experience themes across five EV charging
        applications, including differences by rating group, application,
        and review period.
        """
    )

    st.info(
        "Topic proportions represent probabilistic LDA estimates. Topics "
        "can overlap, and these patterns should not be interpreted as "
        "verified operational failures or causal relationships."
    )

    # --------------------------------------------------------
    # SECTION 1 — OVERALL TOPIC LANDSCAPE
    # --------------------------------------------------------

    st.divider()
    st.subheader("1. Overall Complaint Topic Landscape")

    distribution = datasets["topic_distribution"].copy()
    distribution = distribution.sort_values(
        "percentage",
        ascending=True,
    )

    total_reviews = int(distribution["review_count"].sum())

    col1, col2 = st.columns(2)

    col1.metric(
        "English Reviews Analyzed",
        f"{total_reviews:,}",
    )

    col2.metric(
        "Identified Topics",
        f"{len(distribution)}",
    )

    fig = px.bar(
        distribution,
        x="percentage",
        y="topic_name",
        orientation="h",
        text=distribution["percentage"].map(
            lambda value: f"{value:.1f}%"
        ),
        hover_data={
            "review_count": True,
            "percentage": ":.2f",
        },
        labels={
            "percentage": "Share of reviews (%)",
            "topic_name": "",
        },
    )

    fig.update_traces(
        marker_color="#168F91",
        textposition="outside",
        cliponaxis=False,
    )

    fig.update_layout(
        height=430,
        xaxis_range=[
            0,
            float(distribution["percentage"].max()) * 1.25,
        ],
        template="plotly_white",
        font=dict(family="Inter, sans-serif", color="#405469"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=10, r=35, t=20, b=20),
        yaxis_title=None,
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Each review is represented by its highest-probability LDA topic "
        "for this distribution. Percentages use all 2,200 English reviews."
    )

    # --------------------------------------------------------
    # SECTION 2 — TOPIC DISTRIBUTION BY RATING GROUP
    # --------------------------------------------------------

    st.divider()
    st.subheader("2. Topic Composition by Rating Group")

    rating_data = datasets["topic_by_rating"].copy()
    rating_data = format_topic_data(rating_data)

    rating_data["rating_group"] = pd.Categorical(
        rating_data["rating_group"],
        categories=rating_order,
        ordered=True,
    )

    rating_data = rating_data.sort_values("rating_group")

    rating_melted = rating_data.melt(
        id_vars=["rating_group", "review_count"],
        value_vars=topic_columns,
        var_name="topic",
        value_name="percentage",
    )

    rating_melted["topic_name"] = rating_melted["topic"].map(
        topic_names
    )

    selected_rating_topics = st.multiselect(
        "Topics to compare",
        options=list(topic_names.values()),
        default=list(topic_names.values()),
        key="rating_topic_filter",
    )

    filtered_rating = rating_melted[
        rating_melted["topic_name"].isin(selected_rating_topics)
    ]

    rating_fig = px.bar(
        filtered_rating,
        x="topic_name",
        y="percentage",
        color="rating_group",
        barmode="group",
        category_orders={
            "rating_group": rating_order,
            "topic_name": list(topic_names.values()),
        },
        hover_data={
            "review_count": True,
            "percentage": ":.2f",
        },
        labels={
            "topic_name": "",
            "percentage": "Mean topic proportion (%)",
            "rating_group": "Rating group",
        },
        color_discrete_map={
            "Dissatisfied": "#C05B5B",
            "Neutral": "#D6A64F",
            "Satisfied": "#168F91",
        },
    )

    rating_fig.update_layout(
        height=480,
        template="plotly_white",
        font=dict(family="Inter, sans-serif", color="#405469"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=10, r=20, t=25, b=120),
        xaxis=dict(tickangle=-30),
        yaxis_title="Mean topic proportion (%)",
        legend_title="Rating group",
    )

    st.plotly_chart(rating_fig, use_container_width=True)

    st.caption(
        "Values are mean topic proportions within each rating group, "
        "not the percentage of reviews assigned exclusively to each topic. "
        "The rating-group sample sizes are shown in the hover information."
    )

    # --------------------------------------------------------
    # SECTION 3 — APPLICATION COMPARISON
    # --------------------------------------------------------

    st.divider()
    st.subheader("3. Application-Level Topic Profiles")

    app_data = datasets["topic_by_app"].copy()
    app_data = format_topic_data(app_data)

    app_melted = app_data.melt(
        id_vars=["app_name", "review_count"],
        value_vars=topic_columns,
        var_name="topic",
        value_name="percentage",
    )

    app_melted["topic_name"] = app_melted["topic"].map(
        topic_names
    )

    selected_app_topics = st.multiselect(
        "Topics to display",
        options=list(topic_names.values()),
        default=list(topic_names.values()),
        key="app_topic_filter",
    )

    filtered_app = app_melted[
        app_melted["topic_name"].isin(selected_app_topics)
    ]

    app_fig = px.bar(
        filtered_app,
        x="app_name",
        y="percentage",
        color="topic_name",
        barmode="stack",
        category_orders={
            "app_name": app_order,
            "topic_name": list(topic_names.values()),
        },
        hover_data={
            "review_count": True,
            "percentage": ":.2f",
        },
        labels={
            "app_name": "",
            "percentage": "Mean topic proportion (%)",
            "topic_name": "Topic",
        },
        color_discrete_sequence=[
            "#168F91",
            "#4F91A6",
            "#6479A5",
            "#8B78A8",
            "#C08B62",
            "#D0AA55",
            "#A7B66A",
        ],
    )

    app_fig.update_layout(
        height=500,
        template="plotly_white",
        font=dict(family="Inter, sans-serif", color="#405469"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=10, r=20, t=25, b=20),
        yaxis_title="Mean topic proportion (%)",
        legend_title="Complaint topic",
    )

    st.plotly_chart(app_fig, use_container_width=True)

    st.caption(
        "Stacked bars show the distribution of mean topic proportions "
        "within each application. Differences describe this review sample, "
        "not comparative app performance."
    )

    st.markdown("#### Dissatisfied vs. satisfied reviews")

    app_rating_data = datasets["topic_by_app_rating"].copy()
    app_rating_data = format_topic_data(app_rating_data)

    selected_app = st.selectbox(
        "Select an application",
        options=app_order,
        key="app_rating_selector",
    )

    comparison_data = app_rating_data[
        (app_rating_data["app_name"] == selected_app)
        & (
            app_rating_data["rating_group"].isin(
                ["Dissatisfied", "Satisfied"]
            )
        )
    ].copy()

    comparison_melted = comparison_data.melt(
        id_vars=["app_name", "rating_group", "review_count"],
        value_vars=topic_columns,
        var_name="topic",
        value_name="percentage",
    )

    comparison_melted["topic_name"] = (
        comparison_melted["topic"].map(topic_names)
    )

    comparison_fig = px.bar(
        comparison_melted,
        x="topic_name",
        y="percentage",
        color="rating_group",
        barmode="group",
        category_orders={
            "rating_group": ["Dissatisfied", "Satisfied"],
            "topic_name": list(topic_names.values()),
        },
        color_discrete_map={
            "Dissatisfied": "#C05B5B",
            "Satisfied": "#168F91",
        },
        hover_data={
            "review_count": True,
            "percentage": ":.2f",
        },
        labels={
            "topic_name": "",
            "percentage": "Mean topic proportion (%)",
            "rating_group": "Rating group",
        },
    )

    comparison_fig.update_layout(
        height=460,
        template="plotly_white",
        font=dict(family="Inter, sans-serif", color="#405469"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=10, r=20, t=25, b=120),
        xaxis=dict(tickangle=-30),
        yaxis_title="Mean topic proportion (%)",
    )

    st.plotly_chart(
        comparison_fig,
        use_container_width=True,
    )

    sample_counts = comparison_data.set_index(
        "rating_group"
    )["review_count"].to_dict()

    st.caption(
        f"Sample sizes for {selected_app}: "
        f"{sample_counts.get('Dissatisfied', 0)} dissatisfied and "
        f"{sample_counts.get('Satisfied', 0)} satisfied reviews."
    )

    st.warning(
        "Some applications have small satisfied-review samples. "
        "In particular, Blink Charging, ChargePoint, and Electrify America "
        "have only 30–42 satisfied reviews. Treat their topic comparisons "
        "as descriptive rather than statistically conclusive."
    )

    # --------------------------------------------------------
    # SECTION 4 — QUARTERLY TOPIC TRENDS
    # --------------------------------------------------------

    st.divider()
    st.subheader("4. Quarterly Topic Trends")

    st.markdown(
        """
        Examine how the composition of review topics varies over time.
        You can view all reviews or focus on dissatisfied reviews.
        """
    )

    temporal_scope = st.selectbox(
        "Review population",
        options=["All reviews", "Dissatisfied only"],
        key="temporal_scope",
    )

    temporal_app = st.selectbox(
        "Application",
        options=["All applications"] + app_order,
        key="temporal_app",
    )

    if temporal_app == "All applications":
        temporal_data = datasets["topic_by_quarter"].copy()
    else:
        temporal_data = datasets["topic_by_app_quarter"].copy()
        temporal_data = temporal_data[
            temporal_data["app_name"] == temporal_app
        ].copy()

    temporal_data = temporal_data[
        temporal_data["review_scope"] == temporal_scope
    ].copy()

    if temporal_data.empty:
        st.warning(
            "No quarterly records are available for this selection."
        )
    else:
        temporal_data = format_topic_data(temporal_data)

        temporal_data = temporal_data.sort_values("quarter")

        temporal_melted = temporal_data.melt(
            id_vars=[
                "quarter",
                "review_count",
                "review_scope",
            ],
            value_vars=topic_columns,
            var_name="topic",
            value_name="percentage",
        )

        temporal_melted["topic_name"] = (
            temporal_melted["topic"].map(topic_names)
        )

        selected_temporal_topics = st.multiselect(
            "Topics to display",
            options=list(topic_names.values()),
            default=list(topic_names.values()),
            key="temporal_topic_filter",
        )

        temporal_melted = temporal_melted[
            temporal_melted["topic_name"].isin(selected_temporal_topics)
        ]

        temporal_fig = px.line(
            temporal_melted,
            x="quarter",
            y="percentage",
            color="topic_name",
            markers=True,
            hover_data={
                "review_count": True,
                "percentage": ":.2f",
            },
            labels={
                "quarter": "Quarter",
                "percentage": "Mean topic proportion (%)",
                "topic_name": "Topic",
            },
            color_discrete_sequence=[
                "#168F91",
                "#4F91A6",
                "#6479A5",
                "#8B78A8",
                "#C08B62",
                "#D0AA55",
                "#A7B66A",
            ],
        )

        temporal_fig.update_layout(
            height=500,
            template="plotly_white",
            font=dict(family="Inter, sans-serif", color="#405469"),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="#FFFFFF",
            margin=dict(l=10, r=20, t=25, b=20),
            yaxis_title="Mean topic proportion (%)",
            legend_title="Complaint topic",
        )

        st.plotly_chart(
            temporal_fig,
            use_container_width=True,
        )

        small_samples = temporal_data[
            temporal_data["review_count"] < 30
        ]

        st.caption(
            f"Quarterly records displayed: {len(temporal_data)}. "
            f"Records with fewer than 30 reviews: {len(small_samples)}."
        )

        if not small_samples.empty:
            small_sample_details = ", ".join(
                f"{row.quarter} ({int(row.review_count)} reviews)"
                for row in small_samples.itertuples()
            )

            st.warning(
                "Small quarterly samples detected: "
                f"{small_sample_details}. Interpret these estimates cautiously. "
                "The 30-review threshold is a screening convention, "
                "not a guarantee of statistical reliability."
            )

        if temporal_app == "ChargePoint":
            st.warning(
                "ChargePoint has quarterly coverage only in 2026 Q3 and "
                "2026 Q4 in this dataset. These observations do not support "
                "a long-term temporal trend interpretation."
            )

        if "2026Q4" in temporal_data["quarter"].values:
            st.info(
                "2026 Q4 is incomplete: the dataset ends on December 1, "
                "2026. It should not be compared with complete quarters "
                "as though it covered the same observation period."
            )

    st.divider()

    st.markdown(
        """
        **How to interpret these findings**

        - Topic proportions are probabilistic LDA estimates.
        - Topic prevalence is not equivalent to verified complaint incidence.
        - Application differences may reflect differences in review composition.
        - Quarterly changes describe the sampled review composition, not actual
          complaint volumes or changes in operational performance.
        - Small samples and uneven review coverage limit direct comparisons.
        """
    )


# ============================================================
# PAGE 04 — MODEL PERFORMANCE
# ============================================================

def render_model_performance():

    st.title("Model Performance")

    st.markdown(
        """
        Evaluate the project's classical and transformer-based
        dissatisfaction classifiers using the same held-out test set.
        """
    )

    st.info(
        "Both models were evaluated on the same 404-review test set. "
        "DistilBERT is the primary model, while Logistic Regression "
        "provides a lightweight and interpretable baseline."
    )

    # --------------------------------------------------------
    # VALIDATED MODEL RESULTS
    # --------------------------------------------------------

    metrics = {
        "Logistic Regression": {
            "Accuracy": 0.920792,
            "Balanced Accuracy": 0.875907,
            "Macro F1": 0.889087,
            "Average Precision": 0.970345,
            "Dissatisfaction Precision": 0.933333,
            "Dissatisfaction Recall": 0.963934,
            "Dissatisfaction F1": 0.948387,
            "Errors": 32,
        },
        "DistilBERT": {
            "Accuracy": 0.933168,
            "Balanced Accuracy": 0.897727,
            "Macro F1": 0.907407,
            "Average Precision": 0.9744,
            "Dissatisfaction Precision": 0.945513,
            "Dissatisfaction Recall": 0.967213,
            "Dissatisfaction F1": 0.956234,
            "Errors": 27,
        },
    }

    st.divider()
    st.subheader("1. Model Comparison at a Glance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "DistilBERT Accuracy",
        "93.32%",
        "+1.24 pp",
    )

    col2.metric(
        "DistilBERT Macro F1",
        "90.74%",
        "+1.83 pp",
    )

    col3.metric(
        "Dissatisfaction Recall",
        "96.72%",
        "+0.33 pp",
    )

    col4.metric(
        "Prediction Errors",
        "27",
        "5 fewer",
        delta_color="inverse",
    )

    st.caption(
        "Changes are calculated relative to Logistic Regression. "
        "Percentage-point differences are not percentage changes."
    )

    # --------------------------------------------------------
    # SECTION 2 — METRIC COMPARISON
    # --------------------------------------------------------

    st.divider()
    st.subheader("2. Performance Metrics")

    selected_metrics = [
        "Accuracy",
        "Balanced Accuracy",
        "Macro F1",
        "Average Precision",
        "Dissatisfaction Precision",
        "Dissatisfaction Recall",
        "Dissatisfaction F1",
    ]

    comparison_rows = []

    for model_name, values in metrics.items():
        for metric_name in selected_metrics:
            comparison_rows.append(
                {
                    "Model": model_name,
                    "Metric": metric_name,
                    "Score": values[metric_name] * 100,
                }
            )

    comparison_df = pd.DataFrame(comparison_rows)

    metric_fig = px.bar(
        comparison_df,
        x="Metric",
        y="Score",
        color="Model",
        barmode="group",
        color_discrete_map={
            "Logistic Regression": "#4C78A8",
            "DistilBERT": "#F58518",
        },
        labels={
            "Metric": "",
            "Score": "Score (%)",
            "Model": "Model",
        },
        hover_data={
            "Score": ":.2f",
        },
    )

    metric_fig.update_layout(
        height=480,
        template="plotly_white",
        font=dict(
            family="Inter, sans-serif",
            color="#405469",
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=10, r=20, t=25, b=130),
        xaxis=dict(tickangle=-30),
        yaxis=dict(range=[0, 105]),
        legend_title="Model",
    )

    st.plotly_chart(
        metric_fig,
        use_container_width=True,
    )

    st.caption(
        "All metrics are calculated on the same held-out test set. "
        "Average Precision summarizes precision-recall performance "
        "across classification thresholds."
    )

    # --------------------------------------------------------
    # SECTION 3 — CONFUSION MATRICES
    # --------------------------------------------------------

    st.divider()
    st.subheader("3. Confusion Matrix Comparison")

    st.markdown(
        """
        The confusion matrices show how each model classified the
        404 held-out reviews.
        """
    )

    logistic_matrix = [
        [78, 21],
        [11, 294],
    ]

    distilbert_matrix = [
        [82, 17],
        [10, 295],
    ]

    labels = [
        "Satisfied",
        "Dissatisfied",
    ]

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Logistic Regression")

        lr_fig = px.imshow(
            logistic_matrix,
            text_auto=True,
            x=labels,
            y=labels,
            color_continuous_scale=[
                "#F1F5F8",
                "#6479A5",
            ],
            aspect="auto",
            labels={
                "x": "Predicted class",
                "y": "Actual class",
                "color": "Reviews",
            },
        )

        lr_fig.update_layout(
            height=370,
            template="plotly_white",
            font=dict(
                family="Inter, sans-serif",
                color="#405469",
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="#FFFFFF",
            margin=dict(l=10, r=10, t=20, b=20),
        )

        st.plotly_chart(
            lr_fig,
            use_container_width=True,
        )

        st.caption("32 incorrect predictions.")

    with col2:

        st.markdown("#### DistilBERT")

        bert_fig = px.imshow(
            distilbert_matrix,
            text_auto=True,
            x=labels,
            y=labels,
            color_continuous_scale=[
                "#E8F4F2",
                "#168F91",
            ],
            aspect="auto",
            labels={
                "x": "Predicted class",
                "y": "Actual class",
                "color": "Reviews",
            },
        )

        bert_fig.update_layout(
            height=370,
            template="plotly_white",
            font=dict(
                family="Inter, sans-serif",
                color="#405469",
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="#FFFFFF",
            margin=dict(l=10, r=10, t=20, b=20),
        )

        st.plotly_chart(
            bert_fig,
            use_container_width=True,
        )

        st.caption("27 incorrect predictions.")

    st.markdown(
        """
        **Confusion matrix interpretation**

        - Top-left: correctly predicted satisfied reviews.
        - Top-right: satisfied reviews incorrectly classified as dissatisfied.
        - Bottom-left: dissatisfied reviews incorrectly classified as satisfied.
        - Bottom-right: correctly predicted dissatisfied reviews.
        """
    )

    # --------------------------------------------------------
    # SECTION 4 — MODEL SELECTION
    # --------------------------------------------------------

    st.divider()
    st.subheader("4. Model Selection and Trade-offs")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
            **DistilBERT — Primary model**

            - Higher accuracy and balanced accuracy.
            - Higher Macro F1 and Average Precision.
            - Better dissatisfaction precision and recall.
            - Contextual language representations.
            - Greater computational requirements.
            """
        )

    with col2:

        st.markdown(
            """
            **Logistic Regression — Baseline model**

            - Strong performance with TF-IDF features.
            - Lightweight and comparatively inexpensive inference.
            - Easier to inspect through model coefficients.
            - Produces probability estimates.
            - Suitable as a practical baseline.
            """
        )

    st.success(
        "Model selection: DistilBERT was retained as the primary "
        "experimental model because it outperformed Logistic Regression "
        "on all reported test metrics. Logistic Regression remains "
        "valuable as the lightweight baseline."
    )

    # --------------------------------------------------------
    # SECTION 5 — LIMITATIONS
    # --------------------------------------------------------

    st.divider()
    st.subheader("5. Evaluation Limitations")

    st.markdown(
        """
        - **Rating-derived target:** Satisfaction labels are inferred
          from App Store ratings, not independently verified customer
          satisfaction assessments.
        - **Class imbalance:** The binary modeling population contains
          substantially more dissatisfied than satisfied reviews.
        - **Single held-out test set:** Results represent one stratified
          train/test split, not performance across independent datasets.
        - **No external validation:** Generalization to other applications,
          platforms, or review populations has not been established.
        - **No significance testing:** The observed metric improvements
          have not been tested for statistical significance.
        - **Sampling limitations:** The dataset is recent-review-oriented,
          with uneven temporal and application coverage.
        - **DistilBERT availability:** The transformer model was evaluated
          during Phase 5 but was not serialized as a deployable inference
          artifact in this application.
        """
    )

    st.info(
        "These results support a comparative evaluation within the "
        "available dataset. They do not establish production readiness "
        "or guarantee equivalent performance on future customer reviews."
    )


# ============================================================
# PAGE 05 — BUSINESS INSIGHTS
# ============================================================

def render_business_insights():

    st.title("Business Insights")

    st.markdown(
        """
        Translate customer review intelligence into evidence-informed
        investigation priorities, operational recommendations, and
        proposed performance indicators for EV charging application providers.
        """
    )

    st.info(
        "These recommendations are based on patterns in the collected "
        "App Store review sample. They are investigation priorities, "
        "not verified operational defects or quantified business impacts."
    )

    # --------------------------------------------------------
    # SECTION 1 — EXECUTIVE FINDINGS
    # --------------------------------------------------------

    st.divider()
    st.subheader("1. Executive Findings")

    st.markdown(
        """
        Four findings stand out across the five applications.
        """
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Cross-App Payment Signal",
        "5 of 5",
        help=(
            "Topic 7 has a higher mean topic proportion among "
            "dissatisfied reviews in every application."
        ),
    )

    col2.metric(
        "Account & Support Signal",
        "4 of 5",
        help=(
            "Topic 5 has a higher mean topic proportion among "
            "dissatisfied reviews in four application comparisons."
        ),
    )

    col3.metric(
        "Largest Topic 7 Difference",
        "+10.24 pp",
        help="Observed in PlugShare.",
    )

    col4.metric(
        "Consistent Positive Signal",
        "5 of 5",
        help=(
            "Topic 6 has a higher mean topic proportion among "
            "satisfied reviews in all five applications."
        ),
    )

    st.markdown("#### What the findings suggest")

    finding_col1, finding_col2 = st.columns(2)

    with finding_col1:
        st.markdown(
            """
            **Payment integration and charging initiation**

            Topic 7 is the clearest consistent dissatisfaction-associated
            pattern. Payment compatibility, transaction authorization,
            charging initiation, and error communication warrant
            cross-application investigation.

            **Software performance**

            Topic 3 is more prominent among dissatisfied reviews overall.
            ChargePoint has a particularly notable difference of
            **+10.07 percentage points**.
            """
        )

    with finding_col2:
        st.markdown(
            """
            **Account access and customer support**

            Topic 5 is more prominent among dissatisfied reviews overall
            and in four application comparisons. Electrify America,
            EVgo, and PlugShare show notable differences.

            **Usability and charging experience**

            Topic 6 is more prominent among satisfied reviews in all
            five applications. This is a positive experience signal
            worth preserving.
            """
        )

    # --------------------------------------------------------
    # SECTION 2 — APPLICATION-SPECIFIC PRIORITIES
    # --------------------------------------------------------

    st.divider()
    st.subheader("2. Application-Specific Priorities")

    st.markdown(
        """
        Select an application to review its main investigation priorities
        and the evidence supporting them.
        """
    )

    application_insights = {
        "Blink Charging": {
            "primary": "Payment integration and charging initiation",
            "secondary": "Billing and pricing transparency",
            "evidence": (
                "Topic 7 has a +6.77 percentage-point difference "
                "between dissatisfied and satisfied reviews. "
                "Topic 4 is another notable dimension."
            ),
            "actions": [
                "Review payment method compatibility.",
                "Investigate payment authorization and charging initiation.",
                "Review pricing communication and transaction receipts.",
            ],
        },
        "ChargePoint": {
            "primary": "App updates and software performance",
            "secondary": "Account access and customer support",
            "evidence": (
                "Topic 3 is the leading topic in the available application "
                "profile and has a +10.07 percentage-point difference "
                "between dissatisfied and satisfied reviews."
            ),
            "actions": [
                "Review application release and regression testing.",
                "Investigate crash and performance monitoring.",
                "Review account access and recovery workflows.",
            ],
        },
        "EVgo": {
            "primary": "Charger availability and status reliability",
            "secondary": "Billing and payment integration",
            "evidence": (
                "Topic 1 is prominent in the application profile. "
                "Topic 7 has a +8.47 percentage-point difference "
                "between dissatisfied and satisfied reviews. "
                "Topic 5 also shows a notable dissatisfaction-associated difference."
            ),
            "actions": [
                "Validate charger status and availability information.",
                "Review payment integration and charging initiation.",
                "Investigate account-related workflows.",
            ],
        },
        "Electrify America": {
            "primary": "Account registration and customer support",
            "secondary": "Billing and pricing transparency",
            "evidence": (
                "Topic 5 has a +16.72 percentage-point difference "
                "between dissatisfied and satisfied reviews. "
                "Topic 4 and Topic 7 also show dissatisfaction-associated patterns."
            ),
            "actions": [
                "Review registration, authentication, and account recovery.",
                "Assess support accessibility and resolution processes.",
                "Review pricing clarity and transaction communication.",
            ],
        },
        "PlugShare": {
            "primary": "Usability and station discovery",
            "secondary": "Payment integration and charging initiation",
            "evidence": (
                "Topic 6 is prominent in the application profile and "
                "is more strongly represented among satisfied reviews. "
                "Topic 7 has a +10.24 percentage-point difference "
                "between dissatisfied and satisfied reviews."
            ),
            "actions": [
                "Preserve useful navigation and station discovery interactions.",
                "Review payment-related integration and workflows.",
                "Investigate charging initiation and transaction feedback.",
            ],
        },
    }

    selected_application = st.selectbox(
        "Application",
        options=list(application_insights.keys()),
        key="business_insights_application",
    )

    selected_insight = application_insights[selected_application]

    st.markdown(
        f"### {selected_application}"
    )

    priority_col1, priority_col2 = st.columns(2)

    with priority_col1:
        st.markdown("**Primary investigation priority**")
        st.markdown(
            f"### {selected_insight['primary']}"
        )

    with priority_col2:
        st.markdown("**Secondary investigation priority**")
        st.markdown(
            f"### {selected_insight['secondary']}"
        )

    st.markdown("**Supporting evidence**")
    st.write(selected_insight["evidence"])

    st.markdown("**Potential investigation activities**")

    for action in selected_insight["actions"]:
        st.markdown(f"- {action}")

    st.caption(
        "Application priorities are descriptive interpretations of "
        "the available review sample. They are not definitive rankings "
        "of application quality or verified operational weaknesses."
    )

    # --------------------------------------------------------
    # SECTION 3 — PRIORITIZED RECOMMENDATIONS
    # --------------------------------------------------------

    st.divider()
    st.subheader("3. Prioritized Improvement Recommendations")

    st.markdown(
        """
        The following priorities combine dissatisfaction association,
        cross-application consistency, business actionability, and
        evidence limitations.
        """
    )

    recommendations = [
        {
            "priority": "Priority 1",
            "title": "Improve payment integration and charging initiation",
            "evidence": (
                "Topic 7 has a higher mean topic proportion among "
                "dissatisfied reviews in all five applications."
            ),
            "actions": [
                "Review payment method compatibility.",
                "Investigate payment authorization and transaction handling.",
                "Improve charging initiation workflows.",
                "Provide clear error messages, recovery instructions, "
                "and transaction status communication.",
            ],
            "scope": "Cross-application",
        },
        {
            "priority": "Priority 2",
            "title": "Improve application reliability and release quality",
            "evidence": (
                "Topic 3 is more prominent among dissatisfied reviews "
                "overall and particularly notable in ChargePoint."
            ),
            "actions": [
                "Strengthen regression testing before application releases.",
                "Monitor application crashes and performance.",
                "Expand compatibility testing.",
                "Improve post-release defect monitoring and incident communication.",
            ],
            "scope": "Cross-application, with application-specific emphasis",
        },
        {
            "priority": "Priority 3",
            "title": "Improve account access and customer support",
            "evidence": (
                "Topic 5 is more prominent among dissatisfied reviews "
                "overall and in four application comparisons."
            ),
            "actions": [
                "Review registration and authentication workflows.",
                "Improve account recovery processes.",
                "Assess support accessibility.",
                "Monitor support response and resolution processes.",
            ],
            "scope": "Cross-application, with application-specific emphasis",
        },
        {
            "priority": "Priority 4",
            "title": "Improve billing and pricing transparency",
            "evidence": (
                "Topic 4 is more prominent among dissatisfied reviews "
                "overall and notable in Blink Charging and Electrify America."
            ),
            "actions": [
                "Display clear pricing before charging begins.",
                "Improve transaction receipts and fee explanations.",
                "Make transaction history accessible.",
                "Review billing dispute resolution processes.",
            ],
            "scope": "Cross-application, with application-specific emphasis",
        },
        {
            "priority": "Priority 5",
            "title": "Improve charger information and availability accuracy",
            "evidence": (
                "Topic 1 is prominent in several application profiles, "
                "particularly EVgo. However, its mean proportion is higher "
                "among satisfied reviews in the overall rating-group comparison."
            ),
            "actions": [
                "Validate charger status accuracy.",
                "Improve availability update timeliness.",
                "Communicate unavailable station status clearly.",
                "Investigate discrepancies between reported and actual station information.",
            ],
            "scope": "Application-specific emphasis",
        },
        {
            "priority": "Priority 6",
            "title": "Preserve and improve usability and station discovery",
            "evidence": (
                "Topic 6 has a higher mean topic proportion among "
                "satisfied reviews in all five applications."
            ),
            "actions": [
                "Preserve effective navigation and station discovery.",
                "Review user task completion and interaction friction.",
                "Continue improving access to charging information.",
            ],
            "scope": "Cross-application",
        },
    ]

    for recommendation in recommendations:
        with st.expander(
            f"{recommendation['priority']} · {recommendation['title']}"
        ):
            st.markdown("**Supporting evidence**")
            st.write(recommendation["evidence"])

            st.markdown("**Potential improvement activities**")
            for action in recommendation["actions"]:
                st.markdown(f"- {action}")

            st.caption(
                f"Scope: {recommendation['scope']}"
            )

    st.caption(
        "Priority order is a qualitative assessment. It does not represent "
        "quantified financial impact, implementation cost, or expected ROI."
    )

    # --------------------------------------------------------
    # SECTION 4 — PROPOSED MONITORING INDICATORS
    # --------------------------------------------------------

    st.divider()
    st.subheader("4. Proposed Monitoring Indicators")

    st.markdown(
        """
        These operational indicators could help providers evaluate
        whether targeted improvements produce measurable changes.
        """
    )

    monitoring_data = pd.DataFrame(
        [
            {
                "Improvement area": "Payment and charging initiation",
                "Suggested indicators": (
                    "Payment transaction success rate; "
                    "charging session initiation success rate; "
                    "related complaint frequency"
                ),
            },
            {
                "Improvement area": "Software reliability",
                "Suggested indicators": (
                    "Application crash rate; application error rate; "
                    "post-release defect reports"
                ),
            },
            {
                "Improvement area": "Account access and support",
                "Suggested indicators": (
                    "Login success rate; account recovery completion rate; "
                    "support response and resolution time"
                ),
            },
            {
                "Improvement area": "Billing transparency",
                "Suggested indicators": (
                    "Billing dispute frequency; transaction correction "
                    "frequency; unexpected charge complaints"
                ),
            },
            {
                "Improvement area": "Charger information",
                "Suggested indicators": (
                    "Charger status accuracy; availability update latency; "
                    "reported-versus-actual discrepancies"
                ),
            },
            {
                "Improvement area": "Usability and discovery",
                "Suggested indicators": (
                    "Station search success rate; task completion rate; "
                    "usability-related complaint frequency"
                ),
            },
        ]
    )

    st.dataframe(
        monitoring_data,
        use_container_width=True,
        hide_index=True,
    )

    st.warning(
        "These are proposed monitoring indicators. They were not "
        "calculated in this project because application telemetry, "
        "transaction records, charger operational data, and customer "
        "support records were not available."
    )

    # --------------------------------------------------------
    # SECTION 5 — CONTINUOUS IMPROVEMENT FRAMEWORK
    # --------------------------------------------------------

    st.divider()
    st.subheader("5. Continuous Improvement Framework")

    st.markdown(
        """
        Customer review intelligence can serve as an input to an
        operational improvement cycle.
        """
    )

    framework_steps = [
        (
            "1. Diagnose",
            "Combine customer review intelligence with operational data.",
        ),
        (
            "2. Validate",
            "Determine whether reported experiences correspond to measurable product or service problems.",
        ),
        (
            "3. Prioritize",
            "Evaluate confirmed issues using operational severity, customer impact, implementation effort, and business objectives.",
        ),
        (
            "4. Implement",
            "Develop and release targeted improvements.",
        ),
        (
            "5. Monitor",
            "Track operational indicators and subsequent customer feedback.",
        ),
        (
            "6. Reassess",
            "Repeat review analysis to identify changes in customer experience themes.",
        ),
    ]

    framework_cols = st.columns(3)

    for index, (step_title, step_description) in enumerate(framework_steps):
        with framework_cols[index % 3]:
            st.markdown(
                f"""
                <div class="result-card" style="margin-bottom:16px; min-height:125px;">
                    <div class="result-label">{step_title}</div>
                    <div style="color:#405469; font-size:0.88rem; line-height:1.6;">
                        {step_description}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # --------------------------------------------------------
    # SECTION 6 — EVIDENCE LIMITATIONS
    # --------------------------------------------------------

    st.divider()
    st.subheader("6. Evidence Limitations")

    st.markdown(
        """
        **Sampling limitations**
        - The analysis uses 2,250 reviews collected from five applications.
        - The RSS collection is recent-review-oriented, not a random or
          historically representative sample.
        - Application coverage and review date ranges differ.
        - The U.S. storefront does not establish reviewers' actual country
          of residence.

        **Modeling and topic analysis limitations**
        - Dissatisfaction is derived from customer ratings.
        - Model evaluation used one held-out test split, without external
          validation or statistical significance testing.
        - LDA topics are probabilistic, can overlap, and are not verified
          root causes.
        - Topic proportion comparisons are descriptive and were not tested
          for statistical significance.

        **Operational limitations**
        - No application telemetry or crash logs were available.
        - No payment transaction records or charger uptime data were available.
        - No customer support records or financial information were available.
        - Implementation costs, operational severity, and financial returns
          were not measured.
        """
    )

    st.info(
        "The contribution of this analysis is an evidence-informed framework "
        "for turning customer review patterns into business hypotheses. "
        "Confirming root causes and measuring improvement effectiveness "
        "require additional operational data and post-implementation evaluation."
    )


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================


def render_sidebar():

    # Sidebar branding
    st.sidebar.markdown(
        """
        <div style="display:flex; align-items:center; gap:12px; margin-bottom:28px;">
            <div style="
                width:40px;
                height:40px;
                border:1px solid #496176;
                border-radius:10px;
                display:flex;
                align-items:center;
                justify-content:center;
                flex-shrink:0;
            ">
                <svg xmlns="http://www.w3.org/2000/svg"
                    width="23" height="23"
                    viewBox="0 0 24 24"
                    fill="none"
                    stroke="#66D9C2"
                    stroke-width="1.8"
                    stroke-linecap="round"
                    stroke-linejoin="round">
                    <path d="M13 2 3 14h7l-1 8 12-14h-7l-1-6Z"/>
                </svg>
            </div>
            <div style="
                color:#FFFFFF;
                font-size:14px;
                font-weight:650;
                line-height:1.4;
            ">
                EV Charging<br>Experience Intelligence
            </div>
        </div>
        <div style="
            color:#AFC0D0;
            font-size:11px;
            letter-spacing:1.2px;
            text-transform:uppercase;
            margin-bottom:10px;
        ">
            Portfolio Analytics
        </div>
        """,
        unsafe_allow_html=True,
    )

    pages = [
        ("Overview", ":material/dashboard:"),
        ("Review Intelligence", ":material/rate_review:"),
        ("Complaint Intelligence", ":material/analytics:"),
        ("Model Performance", ":material/query_stats:"),
        ("Business Insights", ":material/insights:"),
    ]

    if "active_page" not in st.session_state:
        st.session_state.active_page = "Overview"

    st.sidebar.markdown(
        """
        <div style="
            color:#AFC0D0;
            font-size:11px;
            letter-spacing:1.2px;
            text-transform:uppercase;
            margin:4px 0 10px 0;
        ">
            Navigation
        </div>
        """,
        unsafe_allow_html=True,
    )

    for index, (page_name, page_icon) in enumerate(pages):
        is_active = st.session_state.active_page == page_name

        if st.sidebar.button(
            page_name,
            key=f"nav_{index}",
            icon=page_icon,
            icon_position="left",
            use_container_width=True,
            type="primary" if is_active else "secondary",
        ):
            st.session_state.active_page = page_name
            st.rerun()

    st.sidebar.divider()

    st.sidebar.markdown(
        """
        <div style="
            color:#8295A7;
            font-size:11px;
            line-height:1.6;
            padding-top:2px;
        ">
            © 2026 · Independent Portfolio Project
        </div>
        """,
        unsafe_allow_html=True,
    )

    return st.session_state.active_page



# ============================================================
# APPLICATION ENTRY POINT
# ============================================================

def main():

    page = render_sidebar()

    if page == "Overview":

        try:
            datasets = get_dashboard_data()

        except Exception as exc:
            st.error(
                f"Unable to load dashboard data: {exc}"
            )
            st.stop()

        render_overview(datasets)

    elif page == "Review Intelligence":
        render_review_intelligence()

    elif page == "Complaint Intelligence":
        try:
            datasets = get_dashboard_data()
        except Exception as exc:
            st.error(f"Unable to load dashboard data: {exc}")
            st.stop()

        render_complaint_intelligence(datasets)

    elif page == "Model Performance":
        render_model_performance()

    elif page == "Business Insights":
        render_business_insights()


if __name__ == "__main__":
    main()
