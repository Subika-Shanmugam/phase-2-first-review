# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import os
# import pickle
# import pandas as pd

# import numpy as np
# import joblib

# # Import your other modules
# #from detectors.diet_plate import DietPlateDetector
# # from detectors.stress_voice import StressVoiceDetector
# from trackers.trackers import SugarWaterTracker
# from firebase_utils import send_fcm_notification
# from chatbot.health_ai_chatbot import HealthAIChatbot
# from analysis.bmi_analyzer import calculate_bmi


# # Initialize Flask app
# app = Flask(__name__)
# CORS(app)

# # ==========================
# #  Load ML Model Components
# # ==========================
# MODEL_DIR = os.path.join("model", "models")
# MODEL_PATH = os.path.join(MODEL_DIR, "diabetes_model.pkl")
# SCALER_PATH = os.path.join(MODEL_DIR, "scaler.pkl")
# META_PATH = os.path.join(MODEL_DIR, "meta.pkl")

# model, scaler, meta = None, None, None

# try:
#     with open(MODEL_PATH, "rb") as f:
#         model = pickle.load(f)
#     with open(SCALER_PATH, "rb") as f:
#         scaler = pickle.load(f)
#     with open(META_PATH, "rb") as f:
#         meta = pickle.load(f)
#     print(f"✅ Loaded model: {meta}")
# except Exception as e:
#     print(f"⚠️ Model files not loaded properly: {e}")

# # ==========================
# #  Initialize Other Modules
# # ==========================
# #diet_detector = DietPlateDetector()
# # stress_detector = StressVoiceDetector(model_path="backend/model/models/stress_model.pkl")
# tracker = SugarWaterTracker()
# chatbot = HealthAIChatbot()

# # ==========================
# #  Routes
# # ==========================
# @app.route('/')
# def index():
#     return "🌐 SpeedPT Backend - Running"

# # ---------- Diabetes Prediction ----------
# @app.route('/predict', methods=['POST'])
# def predict():
#     if model is None or scaler is None or meta is None:
#         return jsonify({"error": "Model not loaded. Train and restart the server."}), 500

#     data = request.get_json()
#     if not data or "patient" not in data:
#         return jsonify({"error": "Invalid input. 'patient' data missing."}), 400

#     patient = data["patient"]
#     df = pd.DataFrame([patient])

#     try:
#         X_scaled = scaler.transform(df)
#         prob = model.predict_proba(X_scaled)[0][1]  # Probability for diabetic
#         threshold = meta.get("threshold", 0.5)
#         prediction = 1 if prob >= threshold else 0

#         result = {
#             "prediction": int(prediction),
#             "probability": [round(1 - prob, 4), round(prob, 4)],
#             "threshold_used": threshold,
#             "model_name": meta.get("model_name", "Unknown"),
#             "interpretation": "Diabetic" if prediction == 1 else "Not Diabetic"
#         }
#         return jsonify(result), 200
#     except Exception as e:
#         return jsonify({"error": f"Prediction failed: {str(e)}"}), 500


# # ---------- Diet Plate Detector ----------
# # @app.route('/upload_food', methods=['POST'])
# # def upload_food():
# #     img = request.files.get('image')
# #     patient_id = request.form.get('patient_id', 'unknown')
# #     if not img:
# #         return jsonify({"error": "no image provided"}), 400
# #     result = diet_detector.analyze_image(img)
# #     return jsonify(result), 200


# # ---------- Stress Voice Detector ----------
# # @app.route('/voice_stress', methods=['POST'])
# # def voice_stress():
# #     audio = request.files.get('audio')
# #     patient_id = request.form.get('patient_id', 'unknown')
# #     if not audio:
# #         return jsonify({"error": "no audio provided"}), 400

# #     score = stress_detector.predict_stress(audio)
# #     if score > 0.75:
# #         send_fcm_notification(patient_id, "High stress detected", f"Stress score {score:.2f}")
# #     return jsonify({"stress_score": float(score)}), 200


# # ---------- Tracker ----------


# @app.route('/track', methods=['POST'])
# def track():
#     payload = request.get_json(force=True)
#     tracker.log(payload)
#     return jsonify({"status": "success"}), 200

# @app.route('/track/logs', methods=['GET'])
# def get_logs():
#     logs = tracker.get_logs()
#     return jsonify(logs), 200

# #chatbot

# @app.route("/chat", methods=["POST"])
# def chat():
#     data = request.get_json(force=True)
#     user_message = data.get("message", "")
#     bot_reply = chatbot.get_reply(user_message)
#     return jsonify({"reply": bot_reply}), 200


# #bmi 
# @app.route('/bmi', methods=['POST'])
# def bmi_analyzer():
#     data = request.get_json()
#     height = data.get('height')
#     weight = data.get('weight')

#     if not height or not weight:
#         return jsonify({"error": "Height and weight are required"}), 400

#     result = calculate_bmi(float(height), float(weight))
#     return jsonify(result)



# # ==========================
# #  Main
# # ==========================
# if __name__ == "__main__":
#     port = int(os.environ.get("PORT", 5000))
#     app.run(host="0.0.0.0", port=port, debug=False)

















from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import pickle
import pandas as pd
import numpy as np

# Import your other modules
from trackers.trackers import SugarWaterTracker

# try:
#     from chatbot.health_ai_chatbot import HealthAIChatbot
#     chatbot = HealthAIChatbot()
# except Exception as e:
#     chatbot = None
#     print("⚠️ Chatbot disabled:", e)

from analysis.bmi_analyzer import calculate_bmi

# CHATBOT
def diabetes_chatbot(message, user_profile=None):
    msg = message.lower()

    # Safety first
    if any(word in msg for word in ["medicine", "tablet", "insulin dose", "drug","medication"]):
        return (
            "I cannot suggest medications. Please consult a qualified doctor "
            "for medical treatment decisions."
        )

    # Diabetes specific advice
    if "diet" in msg or "food" in msg:
        return (
            "For diabetes management, focus on high-fiber foods, vegetables, "
            "whole grains, and reduce sugar and refined carbohydrates."
        )

    if "exercise" in msg or "workout" in msg:
        return (
            "Regular physical activity like walking, cycling, or light cardio "
            "for at least 30 minutes a day can help manage blood sugar levels."
        )

    if "bmi" in msg:
        bmi = user_profile.get("bmi") if user_profile else None

        if bmi is None:
            return (
            "I don't have your BMI data yet. Please calculate your BMI in the app "
            "to receive personalized guidance."
        )

        try:
            bmi = float(bmi)
        except:
            return "Unable to interpret BMI value."

        if bmi > 25:
            return (
            "Your BMI appears to be on the higher side. Gradual weight loss through "
            "balanced diet and regular physical activity can help reduce diabetes risk."
        )
        else:
            return (
            "Your BMI is within a healthy range. Maintaining this can help reduce "
            "diabetes-related complications."
        )




    if "diabetes" in msg:
        if user_profile and user_profile.get("prediction") == 1:
            return (
                "Your recent results indicate a higher diabetes risk. "
                "Lifestyle changes and regular monitoring are strongly advised."
            )
        return (
            "Your diabetes risk appears low. Continue healthy habits and "
            "regular checkups."
        )

    # Default response
    return (
        "I can help with diabetes-related questions like diet, exercise, BMI, "
        "and lifestyle management."
    )


# ==========================
# Initialize Flask app
# ==========================
app = Flask(__name__)
CORS(app)

# ==========================
# Load ML Model Components
# ==========================
MODEL_DIR = os.path.join("model", "models")
MODEL_PATH = os.path.join(MODEL_DIR, "diabetes_model.pkl")
SCALER_PATH = os.path.join(MODEL_DIR, "scaler.pkl")
META_PATH = os.path.join(MODEL_DIR, "meta.pkl")

model, scaler, meta = None, None, None

try:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    with open(SCALER_PATH, "rb") as f:
        scaler = pickle.load(f)
    with open(META_PATH, "rb") as f:
        meta = pickle.load(f)
    print(f"✅ Loaded model: {meta}")
except Exception as e:
    print(f"⚠️ Model files not loaded properly: {e}")

# ==========================
# Feature Names (ORDER MATTERS)
# ==========================
FEATURE_NAMES = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age"
]

# ==========================
# Initialize Other Modules
# ==========================
tracker = SugarWaterTracker()
# chatbot = HealthAIChatbot()

# ==========================
# Routes
# ==========================
@app.route("/")
def index():
    return "🌐 SpeedPT Backend - Running"

# ---------- Diabetes Prediction ----------
@app.route("/predict", methods=["POST"])
def predict():
    if model is None or scaler is None or meta is None:
        return jsonify({"error": "Model not loaded"}), 500

    data = request.get_json()
    patient = data.get("patient")

    df = pd.DataFrame([patient])
    X_scaled = scaler.transform(df)

    prob = model.predict_proba(X_scaled)[0][1]
    threshold = meta.get("threshold", 0.5)
    prediction = 1 if prob >= threshold else 0

    return jsonify({
        "prediction": prediction,
        "probability": [round(1 - prob, 4), round(prob, 4)],
        "interpretation": "Diabetic" if prediction else "Not Diabetic"
    })


# ---------- Explainable AI (NEW FEATURE) ----------
@app.route("/explain", methods=["POST"])
def explain_prediction():
    if model is None or scaler is None or meta is None:
        return jsonify({"error": "Model not loaded"}), 500

    data = request.get_json()
    patient = data.get("patient")

    if not patient:
        return jsonify({"error": "Patient data missing"}), 400

    # Prepare input
    values = [float(patient[f]) for f in FEATURE_NAMES]
    X = np.array(values).reshape(1, -1)
    X_scaled = scaler.transform(X)

    # Prediction
    prob = model.predict_proba(X_scaled)[0]
    threshold = meta.get("threshold", 0.5)
    prediction = 1 if prob[1] >= threshold else 0

    # Feature importance
    importances = model.feature_importances_
    feature_scores = list(zip(FEATURE_NAMES, importances))
    feature_scores.sort(key=lambda x: x[1], reverse=True)

    top_features = [
        {"feature": f, "importance": round(i, 3)}
        for f, i in feature_scores[:3]
    ]

    explanation_text = (
        f"The prediction is mainly influenced by "
        f"{top_features[0]['feature']}, "
        f"{top_features[1]['feature']}, and "
        f"{top_features[2]['feature']}."
    )

    return jsonify({
        "prediction": prediction,
        "probability": {
            "non_diabetic": round(prob[0], 4),
            "diabetic": round(prob[1], 4)
        },
        "top_factors": top_features,
        "explanation": explanation_text
    })


# ---------- Tracker ----------
@app.route("/track", methods=["POST"])
def track():
    payload = request.get_json(force=True)
    tracker.log(payload)
    return jsonify({"status": "success"}), 200

@app.route("/track/logs", methods=["GET"])
def get_logs():
    return jsonify(tracker.get_logs()), 200


# ---------- Chatbot ----------
# @app.route("/chat", methods=["POST"])
# def chat():
#     data = request.get_json(force=True)
#     message = data.get("message", "")
#     reply = chatbot.get_reply(message)
#     return jsonify({"reply": reply})


# chatbot
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    message = data.get("message", "")

    # Fetch user context (simple version)
    user_profile = {}

    try:
        user_profile["prediction"] = data.get("prediction")
        user_profile["bmi"] = data.get("bmi")
    except:
        pass

    reply = diabetes_chatbot(message, user_profile)
    return jsonify({"reply": reply}), 200



# ---------- BMI ----------
@app.route("/bmi", methods=["POST"])
def bmi_analyzer():
    data = request.get_json()
    height = data.get("height")
    weight = data.get("weight")

    if not height or not weight:
        return jsonify({"error": "Height and weight required"}), 400

    return jsonify(calculate_bmi(float(height), float(weight)))


# ==========================
# Main
# ==========================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
