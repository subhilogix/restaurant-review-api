import streamlit as st
from utils import load_data, load_css,apply_filters
import plotly.express as px

st.set_page_config(layout="wide")

st.markdown(
    f"<style>{load_css()}</style>",
    unsafe_allow_html=True
)

df = load_data()
df = apply_filters(df)
# =========================
# PAGE TITLE
# =========================

st.markdown(
    """
    <div class='section-heading'>
        📊 Analytics Overview
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='subtitle'>
        Visual insights from restaurant review analytics
    </div>
    """,
    unsafe_allow_html=True
)
search_term = st.text_input(
    "🔍 Search Reviews"
)
if search_term:

    df = df[
        df["review_text"]
        .str.contains(
            search_term,
            case=False,
            na=False
        )
    ]
csv = df.to_csv(index=False)

st.download_button(

    label="📥 Download CSV",

    data=csv,

    file_name="restaurant_reviews.csv",

    mime="text/csv"
)
# =========================
# LAYOUT
# =========================

left_col, right_col = st.columns([1, 1])

# =========================
# SENTIMENT DONUT
# =========================

with left_col:

    st.markdown("## Sentiment Distribution")

    sentiment_counts = (
        df["sentiment"]
        .value_counts()
        .reset_index()
    )

    sentiment_counts.columns = [
        "Sentiment",
        "Count"
    ]

    fig1 = px.pie(
        sentiment_counts,
        names="Sentiment",
        values="Count",
        hole=0.72,

        color="Sentiment",

        color_discrete_map={
            "positive": "#10b981",
            "neutral": "#f59e0b",
            "negative": "#ef4444"
        }
    )

    fig1.update_traces(
        textposition="inside",
        textinfo="percent"
    )

    fig1.update_layout(

        height=360,

        margin=dict(
            t=10,
            b=10,
            l=10,
            r=10
        ),

        paper_bgcolor="white",

        showlegend=True,

        legend=dict(
            orientation="h",
            y=-0.1
        ),

        font=dict(
            size=13,
            color="#111827"
        )
    )

    st.plotly_chart(
        fig1,
        width="stretch"
    )

# =========================
# SEVERITY BAR
# =========================

with right_col:

    st.markdown("## Severity Breakdown")

    severity_counts = (
        df["severity"]
        .value_counts()
        .reset_index()
    )

    severity_counts.columns = [
        "Severity",
        "Count"
    ]

    fig2 = px.bar(
        severity_counts,

        x="Severity",
        y="Count",

        color="Severity",

        color_discrete_map={
            "low": "#38bdf8",
            "medium": "#fbbf24",
            "high": "#fb7185",
            "critical": "#ef4444"
        }
    )

    fig2.update_traces(
        width=0.35
    )

    fig2.update_layout(

        height=360,

        margin=dict(
            t=10,
            b=10,
            l=10,
            r=10
        ),

        paper_bgcolor="white",

        plot_bgcolor="white",

        showlegend=False,

        xaxis_title="",
        yaxis_title="Reviews",

        font=dict(
            size=13,
            color="#111827"
        )
    )

    st.plotly_chart(
        fig2,
        width="stretch"
    )