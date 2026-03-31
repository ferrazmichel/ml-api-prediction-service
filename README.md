# ML Prediction API

This project demonstrates how to build a production-ready Machine Learning API using Flask.

## Features
- Trained regression model using Scikit-learn
- REST API for predictions
- JSON input/output
- Modular structure (train, model, API)

## How to run

```bash
pip install -r requirements.txt
python train.py
python app.py

## Example Response

{
  "prediction": 150.23
}

## Error Handling

The API validates input data and returns appropriate error messages.

Example:

{
  "error": "Invalid input. Expected 10 features."
}

👉 “Future improvements”
- Deploy on AWS
- Add monitoring
- Add logging