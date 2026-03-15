import yfinance as yf
import numpy as np
from model import train_model

model, scaler = train_model()

def predict_stock(stock):

    data = yf.download(stock, period="6mo")

    close_prices = data["Close"].values.reshape(-1,1)

    scaled = scaler.transform(close_prices)

    last_60 = scaled[-60:]

    X_test = np.array([last_60])

    prediction = model.predict(X_test)

    predicted_price = scaler.inverse_transform(prediction)[0][0]

    current_price = close_prices[-1][0]

    trend = "UP" if predicted_price > current_price else "DOWN"

    return {
        "stock": stock,
        "current_price": round(float(current_price),2),
        "predicted_price": round(float(predicted_price),2),
        "trend": trend
    }