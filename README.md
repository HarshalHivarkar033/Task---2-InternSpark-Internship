# Customer Churn Prediction API Deployment

## Project Overview

This project deploys a Customer Churn Prediction Machine Learning model using Flask API and Docker. The API accepts customer data as input and predicts whether the customer is likely to churn.

---

## Technologies Used

* Python
* Flask
* Scikit-learn
* Docker
* Pickle

---

## Files Included

* `app.py` → Flask API
* `test.py` → API testing script
* `churn_model.pkl` → Trained ML model
* `scaler.pkl` → Feature scaler
* `requirements.txt` → Required libraries
* `Dockerfile` → Docker configuration

---

## API Endpoint

### Home Endpoint

```bash
GET /
```

Response:

```bash
Customer Churn Prediction API Running
```

---

### Prediction Endpoint

```bash
POST /predict
```

Example Request:

```json
{
    "features":[
        1,0,0,1,5,2,50,1000,1,0,
        1,0,0,1,70,2000,0,1,0
    ]
}
```

Example Response:

```json
{
    "prediction": 0,
    "churn_probability": 0.12
}
```

---

## Run Locally

### Install Requirements

```bash
pip install -r requirements.txt
```

### Run Flask App

```bash
python app.py
```

API runs on:

```bash
http://127.0.0.1:5000
```

---

## Docker Setup

### Build Docker Image

```bash
docker build -t churn-api .
```

### Run Docker Container

```bash
docker run -p 5000:5000 churn-api
```

---

## Test API

```bash
python test.py
```

---

## Conclusion

This project demonstrates how to deploy a Machine Learning model as a REST API using Flask and Docker for scalable deployment.
