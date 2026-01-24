# inside backend/app.py (where other imports are)
import os
import pickle
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

MODEL_DIR = os.path.join("model","models")
MODEL_PATH = os.path.join(MODEL_DIR, "diabetes_model.pkl")
SCALER_PATH = os.path.join(MODEL_DIR, "scaler.pkl")
META_PATH = os.path.join(MODEL_DIR, "meta.pkl")

# load model once at startup
if not os.path.exists(MODEL_PATH) or not os.path.exists(SCALER_PATH) or not os.path.exists(META_PATH):
    print("Model files missing - run training first.")
    model = None
    scaler = None
    meta = None
else:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    with open(SCALER_PATH, "rb") as f:
        scaler = pickle.load(f)
    with open(META_PATH, "rb") as f:
        meta = pickle.load(f)
    print("Loaded model:", meta)

@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error":"Model not found. Train model first."}), 500

    data = request.get_json()
    patient = data.get("patient")
    if patient is None:
        return jsonify({"error":"No patient data provided."}), 400

    # ensure column order consistent with training
    df = pd.DataFrame([patient])
    # apply scaler
    X_scaled = scaler.transform(df)
    probs = model.predict_proba(X_scaled)[0][1]  # probability for class 1
    thresh = meta.get("threshold", 0.5)
    pred = 1 if probs >= thresh else 0

    return jsonify({
        "prediction": int(pred),
        "probability": [ round(1-probs,4), round(probs,4) ],  # [prob_class0, prob_class1]
        "threshold_used": thresh,
        "explain": {"model": meta.get("model_name")}
    })
