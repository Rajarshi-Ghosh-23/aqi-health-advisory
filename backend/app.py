from flask_cors import CORS
from flask import Flask, request, jsonify
import pickle
import pandas as pd

from utils.aqi_fetcher import fetch_aqi
from rules.health_rules import generate_health_advice

app = Flask(__name__)
CORS(app)

# Load ML model
with open("model/risk_model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    age = data["age"]
    has_asthma = data["has_asthma"]
    has_heart = data["has_heart_disease"]
    activity = data["activity_level"]
    lat = data["lat"]
    lon = data["lon"]

    # Fetch AQI
    aqi_data = fetch_aqi(lat, lon)
    if aqi_data is None:
        return jsonify({"error": "AQI data unavailable"}), 500

    # Prepare ML input
    input_df = pd.DataFrame([{
        "age": age,
        "pm2_5": aqi_data["pm2_5"],
        "pm10": aqi_data["pm10"],
        "aqi": aqi_data["aqi"],
        "has_asthma": has_asthma,
        "has_heart_disease": has_heart,
        "activity_level": activity
    }])

    # ML prediction
    risk = int(model.predict(input_df)[0])

    # Rule-based advice
    advice = generate_health_advice(risk, has_asthma, has_heart, activity)

    return jsonify({
        "risk_level": risk,
        "aqi": aqi_data,
        "advice": advice
    })

@app.route("/")
def home():
    return "AQI Health Advisory Backend Running"

if __name__ == "__main__":
    app.run(debug=True)
