from flask import Flask, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

# Load model
model = pickle.load(open("churn_model.pkl", "rb"))

# Load scaler
scaler = pickle.load(open("scaler.pkl", "rb"))


@app.route("/")
def home():

    return "Customer Churn Prediction API Running"


@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    features = np.array(data["features"]).reshape(1, -1)

    scaled_features = scaler.transform(features)

    prediction = model.predict(scaled_features)[0]

    probability = model.predict_proba(scaled_features)[0][1]

    result = {

        "prediction": int(prediction),

        "churn_probability": float(probability)
    }

    return jsonify(result)


if __name__ == "__main__":

    app.run(debug=True)