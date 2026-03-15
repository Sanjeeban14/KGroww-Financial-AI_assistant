from flask import Flask, jsonify, request
from scraper import scrape_news
from sentiment import analyze_sentiment

app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return "Financial News Sentiment API is running"


# News API
@app.route("/news", methods=["GET"])
def news():

    # get stock query parameter
    stock = request.args.get("stock")

    # scrape news
    headlines = scrape_news(stock)

    # analyze sentiment
    results = analyze_sentiment(headlines)

    # count sentiment types
    positive = sum(1 for r in results if r["sentiment"] == "POSITIVE")
    negative = sum(1 for r in results if r["sentiment"] == "NEGATIVE")
    neutral = len(results) - positive - negative

    # determine market sentiment
    if positive > negative:
        market_sentiment = "Bullish"
    elif negative > positive:
        market_sentiment = "Bearish"
    else:
        market_sentiment = "Neutral"

    # return JSON response
    return jsonify({
        "status": "success",
        "stock": stock,
        "market_sentiment": market_sentiment,
        "sentiment_summary": {
            "positive": positive,
            "negative": negative,
            "neutral": neutral
        },
        "total_news": len(results),
        "data": results
    })


if __name__ == "__main__":
    app.run(debug=True, port=5001)