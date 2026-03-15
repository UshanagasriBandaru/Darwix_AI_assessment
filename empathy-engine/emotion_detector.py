from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def detect_emotion(text: str) -> str:
    """Returns 'happy', 'frustrated', or 'neutral' based on VADER compound score."""
    scores = analyzer.polarity_scores(text)
    compound = scores["compound"]

    if compound >= 0.05:
        return "happy"
    elif compound <= -0.05:
        return "frustrated"
    else:
        return "neutral"
