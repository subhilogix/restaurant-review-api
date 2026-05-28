import streamlit as st
from utils import load_data, load_css,apply_filters
import pandas as pd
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
        🔑 Keyword Insights
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='subtitle'>
        NLP-powered keyword analytics from restaurant reviews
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
# EXTRACT KEYWORDS
# =========================

all_keywords = []

for keyword_string in df["keywords"]:

    if pd.notna(keyword_string):

        words = keyword_string.split(",")

        for word in words:

            cleaned = word.strip().lower()

            if cleaned:
                all_keywords.append(cleaned)

keyword_df = pd.DataFrame(
    all_keywords,
    columns=["keyword"]
)

keyword_counts = (
    keyword_df["keyword"]
    .value_counts()
    .reset_index()
)

keyword_counts.columns = [
    "Keyword",
    "Count"
]

top_keywords = keyword_counts.head(5)

# =========================
# LAYOUT
# =========================

left_col, right_col = st.columns([1, 1])

# =========================
# DONUT CHART
# =========================

with left_col:

    st.markdown("## Keyword Distribution")

    donut = px.pie(
        top_keywords,
        names="Keyword",
        values="Count",
        hole=0.72,

        color_discrete_sequence=[
            "#6366f1",
            "#f97316",
            "#06b6d4",
            "#ec4899",
            "#10b981"
        ]
    )

    donut.update_traces(
        textposition="inside",
        textinfo="percent"
    )

    donut.update_layout(

        height=340,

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
            y=-0.12
        ),

        font=dict(
            size=13,
            color="#111827"
        )
    )

    st.plotly_chart(
        donut,
        width="stretch"
    )

# =========================
# BAR CHART
# =========================

with right_col:

    st.markdown("## Top Keywords")

    chart_data = keyword_counts.head(5)

    fig = px.bar(

        chart_data,

        x="Count",
        y="Keyword",

        orientation="h",

        color="Keyword",

        color_discrete_sequence=[
            "#6366f1",
            "#f97316",
            "#06b6d4",
            "#ec4899",
            "#10b981"
        ]
    )

    fig.update_traces(
        width=0.38
    )

    fig.update_layout(

        height=340,

        margin=dict(
            t=10,
            b=10,
            l=10,
            r=10
        ),

        paper_bgcolor="white",

        plot_bgcolor="white",

        showlegend=False,

        yaxis=dict(
            categoryorder="total ascending"
        ),

        xaxis_title="Mentions",
        yaxis_title="",

        font=dict(
            size=13,
            color="#111827"
        )
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )