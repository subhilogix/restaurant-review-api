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
df= apply_filters(df)
# =====================================================
# PAGE HEADER
# =====================================================



st.markdown(
    """
    <p style='color:#666;
              font-size:20px;
              margin-bottom:40px;'>

    Operational insights and customer satisfaction
    analytics for restaurants

    </p>
    """,
    unsafe_allow_html=True
)

# =====================================================
# RESTAURANT AGGREGATIONS
# =====================================================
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
restaurant_stats = (

    df.groupby(
        [
            "restaurant_id",
            "restaurant_name",
            "location",
            "cuisine"
        ]
    )

    .agg({

        "rating": "mean",

        "id": "count",

        "severity": lambda x:
            (x == "critical").sum(),

        "sentiment": lambda x:
            (x == "positive").sum()

    })

    .reset_index()
)

restaurant_stats.columns = [

    "restaurant_id",

    "restaurant_name",

    "location",

    "cuisine",

    "avg_rating",

    "total_reviews",

    "critical_reviews",

    "positive_reviews"
]

# =====================================================
# CALCULATIONS
# =====================================================

restaurant_stats["positive_percentage"] = (

    restaurant_stats["positive_reviews"]

    / restaurant_stats["total_reviews"]

) * 100

restaurant_stats["avg_rating"] = (
    restaurant_stats["avg_rating"]
    .round(2)
)

restaurant_stats["positive_percentage"] = (
    restaurant_stats["positive_percentage"]
    .round(1)
)

# =====================================================
# BEST & WORST RESTAURANT
# =====================================================

best_restaurant = restaurant_stats.sort_values(
    by="avg_rating",
    ascending=False
).iloc[0]

worst_restaurant = restaurant_stats.sort_values(
    by="critical_reviews",
    ascending=False
).iloc[0]

# =====================================================
# HIGHLIGHT CARDS
# =====================================================

col1, col2 = st.columns(2)

with col1:

    with st.container(border=True):

        st.subheader(
            "🏆 Best Performing Restaurant"
        )

        st.markdown("---")

        st.markdown(
            f"## {best_restaurant['restaurant_name']}"
        )

        st.metric(
            "⭐ Average Rating",
            best_restaurant["avg_rating"]
        )

        st.metric(
            "😊 Positive Reviews %",
            f"{best_restaurant['positive_percentage']}%"
        )

with col2:

    with st.container(border=True):

        st.subheader(
            "🚨 Needs Attention"
        )

        st.markdown("---")

        st.markdown(
            f"## {worst_restaurant['restaurant_name']}"
        )

        st.metric(
            "🚨 Critical Complaints",
            worst_restaurant["critical_reviews"]
        )

        st.metric(
            "⭐ Average Rating",
            worst_restaurant["avg_rating"]
        )

st.markdown("<br>", unsafe_allow_html=True)

# =====================================================
# RESTAURANT PERFORMANCE CARDS
# =====================================================

st.markdown(
    "## 📋 Restaurant Performance Overview"
)

for _, row in restaurant_stats.iterrows():

    # =================================================
    # STATUS
    # =================================================

    if row["avg_rating"] >= 4:

        status = "🟢 Excellent"

    elif row["avg_rating"] >= 3:

        status = "🟡 Moderate"

    else:

        status = "🔴 Needs Attention"

    # =================================================
    # FILTER REVIEWS
    # =================================================

    restaurant_reviews = df[
        df["restaurant_id"]
        == row["restaurant_id"]
    ]

    # =================================================
    # KEYWORD EXTRACTION
    # =================================================

    all_keywords = []

    for keyword_string in restaurant_reviews["keywords"]:

        if keyword_string:

            words = keyword_string.split(",")

            for word in words:

                all_keywords.append(
                    word.strip()
                )

    keyword_series = pd.Series(
        all_keywords
    )

    top_keywords = ", ".join(

        keyword_series
        .value_counts()
        .head(3)
        .index
        .tolist()

    )

    # =================================================
    # RESTAURANT CARD
    # =================================================

    with st.container(border=True):

        top_col1, top_col2 = st.columns([3, 1])

        # =============================================
        # LEFT SIDE
        # =============================================

        with top_col1:

            st.subheader(
                f"🍽️ {row['restaurant_name']}"
            )

            st.write(
                f"📍 {row['location']}"
            )

            st.write(
                f"🍴 Cuisine: {row['cuisine']}"
            )

        # =============================================
        # RIGHT SIDE
        # =============================================

        with top_col2:

            st.metric(
                "⭐ Rating",
                row["avg_rating"]
            )

        st.markdown("---")

        stat_col1, stat_col2 = st.columns(2)

        # =============================================
        # STATS LEFT
        # =============================================

        with stat_col1:

            st.write(
                f"📝 Total Reviews: "
                f"{row['total_reviews']}"
            )

            st.write(
                f"😊 Positive Reviews: "
                f"{row['positive_percentage']}%"
            )

        # =============================================
        # STATS RIGHT
        # =============================================

        with stat_col2:

            st.write(
                f"🚨 Critical Reviews: "
                f"{row['critical_reviews']}"
            )

            st.write(
                f"🚦 Status: {status}"
            )

        st.markdown("---")

        st.write(
            f"🔑 Top Keywords: "
            f"{top_keywords}"
        )

        st.markdown("<br>", unsafe_allow_html=True)

# =====================================================
# COMPARISON TABLE
# =====================================================

st.markdown(
    "## 📊 Restaurant Comparison Table"
)

comparison_df = restaurant_stats[[
    "restaurant_name",
    "location",
    "cuisine",
    "avg_rating",
    "total_reviews",
    "positive_percentage",
    "critical_reviews"
]]

comparison_df.columns = [
    "Restaurant",
    "Location",
    "Cuisine",
    "Avg Rating",
    "Total Reviews",
    "Positive %",
    "Critical Reviews"
]

st.dataframe(
    comparison_df,
    use_container_width=True
)

# =====================================================
# COMMON COMPLAINT KEYWORDS
# =====================================================

st.markdown(
    "## 🚨 Most Common Complaint Keywords"
)

negative_reviews = df[
    df["sentiment"] == "negative"
]

complaint_keywords = []

for keyword_string in negative_reviews["keywords"]:

    if keyword_string:

        words = keyword_string.split(",")

        for word in words:

            complaint_keywords.append(
                word.strip()
            )

complaint_df = pd.DataFrame(
    complaint_keywords,
    columns=["keyword"]
)

top_complaints = (

    complaint_df["keyword"]

    .value_counts()

    .head(10)

    .reset_index()
)

top_complaints.columns = [
    "Keyword",
    "Count"
]

fig = px.bar(

    top_complaints,

    x="Count",
    y="Keyword",

    orientation="h",

    color="Count",

    color_continuous_scale=[
        "#ffb4a2",
        "#ff758f",
        "#d62828"
    ]
)

fig.update_layout(

    paper_bgcolor="white",

    plot_bgcolor="white",

    font=dict(
        color="#1e1e1e",
        size=14
    ),

    height=500
)

st.plotly_chart(
    fig,
    use_container_width=True
)