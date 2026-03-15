from transformers import pipeline

sentiment_model = pipeline("sentiment-analysis")


def analyze_sentiment(news_list):

    results = []

    for news in news_list:

        sentiment = sentiment_model(news)[0]

        results.append({
            "headline": news,
            "sentiment": sentiment["label"],
            "score": float(sentiment["score"])
        })

    return results