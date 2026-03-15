import requests
import config
from flask import Blueprint, request, jsonify

api = Blueprint("api", __name__)

@api.route("/api/predict")
def predict():
    stock = request.args.get("stock")
    url = f"{config.PREDICTION_API}?stock={stock}"
    response = requests.get(url)
    return jsonify(response.json())


@api.route("/api/news")
def news():

    response = requests.get(config.NEWS_API)

    return jsonify(response.json())