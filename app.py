from flask import Flask, request, jsonify
from model import load_model

app = Flask(__name__)
model = load_model()

@app.route("/")
def home():
    return "ML Prediction API is running!"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    features = data["features"]

    prediction = model.predict([features])

    return jsonify({
        "prediction": prediction[0]
    })

if __name__ == "__main__":
    app.run(debug=True)