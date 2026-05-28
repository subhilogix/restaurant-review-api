from vaderSentiment.vaderSentiment import (
    SentimentIntensityAnalyzer
)

analyzer = SentimentIntensityAnalyzer()

def analyze_sentiment(text: str):

    scores = analyzer.polarity_scores(text)

    compound_score = scores["compound"]

    if compound_score >= 0.05:
        sentiment = "positive"

    elif compound_score <= -0.05:
        sentiment = "negative"

    else:
        sentiment = "neutral"

    return {
        "sentiment": sentiment,
        "score": compound_score
    }