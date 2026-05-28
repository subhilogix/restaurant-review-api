import streamlit as st
from utils import load_data, load_css,apply_filters
st.set_page_config(layout="wide")

st.markdown(
    f"<style>{load_css()}</style>",
    unsafe_allow_html=True
)

df = load_data()
df= apply_filters(df)
# =========================
# PAGE TITLE
# =========================

st.markdown(
    """
    <div class='section-heading'>
        🚨 Critical Alerts
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='subtitle'>
        Monitor high-severity customer complaints and urgent review insights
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
# FILTER CRITICAL REVIEWS
# =========================

critical_reviews = df[
    df["severity"] == "critical"
]

# =========================
# DISPLAY ALERTS
# =========================

if len(critical_reviews) > 0:

    st.markdown(
        f"""
        ### {len(critical_reviews)} Critical Reviews Detected
        """
    )

    for _, row in critical_reviews.iterrows():

        with st.container(border=True):

            col1, col2 = st.columns([4, 1])

            with col1:

                st.markdown("#### ⚠️ Critical Customer Feedback")

                st.write(row["review_text"])

            with col2:

                st.metric(
                    label="Rating",
                    value=row["rating"]
                )

                st.error("Critical")

            st.markdown("---")

else:

    st.success(
        "✅ No critical reviews detected"
    )

    st.info(
        "Your platform currently has no high-severity customer complaints."
    )