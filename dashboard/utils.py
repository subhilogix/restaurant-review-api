from sqlalchemy import create_engine
import pandas as pd
import streamlit as st
# =====================================================
# DATABASE CONNECTION
# =====================================================

DATABASE_URL = (
    "postgresql://postgres:2007"
    "@localhost:5432/restaurant_review"
)

engine = create_engine(DATABASE_URL)

# =====================================================
# LOAD DATA
# =====================================================

def load_data():

    query = """

    SELECT

        reviews.id,
        reviews.rating,
        reviews.review_text,
        reviews.sentiment,
        reviews.sentiment_score,
        reviews.severity,
        reviews.keywords,
        reviews.auto_response,
        reviews.created_at,

        restaurants.id AS restaurant_id,
        restaurants.name AS restaurant_name,
        restaurants.location,
        restaurants.cuisine


    FROM reviews

    JOIN restaurants
    ON reviews.restaurant_id = restaurants.id

    """

    df = pd.read_sql(query, engine)

    return df

# =====================================================
# LOAD CSS
# =====================================================

def load_css():

    with open("dashboard/assets/styles.css") as f:

        css = f.read()

    return css

def apply_filters(df):

    st.sidebar.header(
        "🔍 Filters"
    )

    # =============================================
    # RESTAURANT FILTER
    # =============================================

    restaurants = ["All"] + sorted(
        df["restaurant_name"]
        .unique()
        .tolist()
    )

    selected_restaurant = st.sidebar.selectbox(
        "🍽️ Restaurant",
        restaurants
    )

    # =============================================
    # SENTIMENT FILTER
    # =============================================

    sentiments = ["All"] + sorted(
        df["sentiment"]
        .unique()
        .tolist()
    )

    selected_sentiment = st.sidebar.selectbox(
        "😊 Sentiment",
        sentiments
    )

    # =============================================
    # SEVERITY FILTER
    # =============================================

    severities = ["All"] + sorted(
        df["severity"]
        .unique()
        .tolist()
    )

    selected_severity = st.sidebar.selectbox(
        "🚨 Severity",
        severities
    )

    # =============================================
    # CUISINE FILTER
    # =============================================

    cuisines = ["All"] + sorted(
        df["cuisine"]
        .unique()
        .tolist()
    )

    selected_cuisine = st.sidebar.selectbox(
        "🍴 Cuisine",
        cuisines
    )

    # =============================================
    # APPLY FILTERS
    # =============================================

    if selected_restaurant != "All":

        df = df[
            df["restaurant_name"]
            == selected_restaurant
        ]

    if selected_sentiment != "All":

        df = df[
            df["sentiment"]
            == selected_sentiment
        ]

    if selected_severity != "All":

        df = df[
            df["severity"]
            == selected_severity
        ]

    if selected_cuisine != "All":

        df = df[
            df["cuisine"]
            == selected_cuisine
        ]

    return df