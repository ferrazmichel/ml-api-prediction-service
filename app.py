from flask import Flask, request, jsonify
from model import load_model
import logging

logging.basicConfig(level=logging.INFO)

app = Flask(__name__)
model = load_model()

@app.route("/")
def home():
    return "ML Prediction API is running!"

@app.route("/predict", methods=["POST"])

def predict():
    data = request.get_json()
    features = data["features"]

    if not isinstance(features, list) or len(features) != 10:
        return jsonify({
            "error": "Invalid input. Expected 10 features."
        }), 400

    prediction = model.predict([features])
    
    logging.info(f"Received input: {features}")
    logging.info(f"Prediction: {prediction[0]}")

    return jsonify({
        "prediction": round(prediction[0], 2),
        "model": "LinearRegression",
        "status": "success"
    })

if __name__ == "__main__":
    app.run(debug=True)