import streamlit as st
from utils import load_data, load_css

st.set_page_config(
    page_title="Restaurant Review Insights",
    page_icon="🍽️",
    layout="wide"
)

st.markdown(
    f"<style>{load_css()}</style>",
    unsafe_allow_html=True
)

df = load_data()

# =========================
# SIDEBAR
# =========================

st.sidebar.title("🍽️ ReviewIQ")

st.sidebar.markdown(
    """
    AI-powered restaurant intelligence platform
    """
)

st.sidebar.markdown("---")

st.sidebar.success("Dashboard Active")

# =========================
# HEADER
# =========================

st.markdown(
    """
    <div class='main-title'>
        Restaurant Review Insights
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='subtitle'>
        AI-powered analytics dashboard for restaurant reviews
    </div>
    """,
    unsafe_allow_html=True
)

# =========================
# METRICS
# =========================

total_reviews = len(df)

critical_reviews = len(
    df[df["severity"] == "critical"]
)

positive_reviews = len(
    df[df["sentiment"] == "positive"]
)

avg_rating = round(
    df["rating"].mean(),
    2
)

cards = [
    ("📝 Total Reviews", total_reviews),
    ("🚨 Critical Reviews", critical_reviews),
    ("😊 Positive Reviews", positive_reviews),
    ("⭐ Average Rating", avg_rating)
]

col1, col2, col3, col4 = st.columns(4)

for col, (title, value) in zip(
    [col1, col2, col3, col4],
    cards
):

    with col:

        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-title'>{title}</div>
            <div class='metric-value'>{value}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# =========================
# PLATFORM OVERVIEW
# =========================
# =========================
# PLATFORM OVERVIEW
# =========================

st.markdown("## Platform Overview")

col1, col2 = st.columns([2, 1])

with col1:

    

    st.subheader("About This Platform")

    st.write(
        """
        Restaurant Review Insights is an AI-powered analytics dashboard
        designed to analyze customer reviews using NLP techniques,
        sentiment analysis, and severity detection.
        """
    )

    st.write(
        """
        The platform helps identify customer satisfaction trends,
        detect critical complaints, and generate actionable
        business insights from review data.
        """
    )

with col2:


    st.subheader("Core Features")

    st.markdown("""
    - Sentiment Analysis
    - Severity Detection
    - Restaurant Analytics
    - Review Intelligence
    - NLP Insights
    - Interactive Dashboard
    """)

# =========================
# RECENT REVIEWS
# =========================

st.markdown(
    """
    <div class='section-heading'>
        Recent Reviews
    </div>
    """,
    unsafe_allow_html=True
)

recent_reviews = df[
    [
        "restaurant_id",
        "rating",
        "sentiment",
        "severity",
        "review_text"
    ]
].head(5)

recent_reviews.columns = [
    "Restaurant ID",
    "Rating",
    "Sentiment",
    "Severity",
    "Review"
]

st.dataframe(
    recent_reviews,
    width="stretch",
    height=300
)