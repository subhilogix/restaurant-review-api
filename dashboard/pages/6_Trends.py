import streamlit as st
from utils import (
    load_data,
    load_css,
    apply_filters
)

import pandas as pd
import plotly.express as px

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    layout="wide"
)

# =====================================================
# LOAD CSS
# =====================================================

st.markdown(
    f"<style>{load_css()}</style>",
    unsafe_allow_html=True
)

# =====================================================
# LOAD DATA
# =====================================================

df = load_data()
df = apply_filters(df)

# =====================================================
# DATETIME CONVERSION
# =====================================================

df["created_at"] = pd.to_datetime(
    df["created_at"]
)

# =====================================================
# HEADER
# =====================================================

st.markdown(
    """
    <div class='section-title'>
        📈 Trends Analytics
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style='color:#666;
              font-size:20px;
              margin-bottom:40px;'>

    Time-based analytics and operational trends

    </p>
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
# =====================================================
# REVIEWS OVER TIME
# =====================================================

st.markdown(
    "## 📝 Reviews Over Time"
)

daily_reviews = (

    df.groupby(
        df["created_at"].dt.date
    )

    .size()

    .reset_index(name="count")
)

fig1 = px.line(

    daily_reviews,

    x="created_at",
    y="count",

    markers=True
)

fig1.update_layout(

    paper_bgcolor="white",

    plot_bgcolor="white",

    font=dict(
        color="#1e1e1e",
        size=14
    ),

    xaxis_title="Date",

    yaxis_title="Total Reviews"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# =====================================================
# SENTIMENT TRENDS
# =====================================================

st.markdown(
    "## 😊 Sentiment Trends"
)

sentiment_trends = (

    df.groupby(
        [
            df["created_at"].dt.date,
            "sentiment"
        ]
    )

    .size()

    .reset_index(name="count")
)

fig2 = px.line(

    sentiment_trends,

    x="created_at",
    y="count",

    color="sentiment",

    markers=True,

    color_discrete_map={

        "positive": "#7b2cbf",

        "neutral": "#c77dff",

        "negative": "#ff758f"
    }
)

fig2.update_layout(

    paper_bgcolor="white",

    plot_bgcolor="white",

    font=dict(
        color="#1e1e1e",
        size=14
    ),

    xaxis_title="Date",

    yaxis_title="Review Count"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)


# =====================================================
# MOST ACTIVE RESTAURANTS
# =====================================================

st.markdown(
    "## 🍽️ Most Active Restaurants"
)

restaurant_activity = (

    df.groupby("restaurant_name")

    .size()

    .reset_index(name="count")
)

restaurant_activity = restaurant_activity.sort_values(
    by="count",
    ascending=False
)

fig4 = px.bar(

    restaurant_activity,

    x="restaurant_name",
    y="count",

    color="count",

    color_continuous_scale=[
        "#7b2cbf",
        "#9d4edd",
        "#ff7b54"
    ]
)

fig4.update_layout(

    paper_bgcolor="white",

    plot_bgcolor="white",

    font=dict(
        color="#1e1e1e",
        size=14
    ),

    xaxis_title="Restaurant",

    yaxis_title="Review Count"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)