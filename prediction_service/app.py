from flask import Flask, jsonify, request
from predictor import predict_stock

app = Flask(__name__)

@app.route("/")
def home():
    return "Stock Prediction API Running"


@app.route("/predict", methods=["GET"])
def predict():

    stock = request.args.get("stock", "AAPL")

    result = predict_stock(stock)

    return jsonify({
        "status": "success",
        "data": result
    })


if __name__ == "__main__":
    app.run(debug=True)