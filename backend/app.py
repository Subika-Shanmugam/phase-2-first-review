from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import pickle
import pandas as pd

# Import your other modules
#from detectors.diet_plate import DietPlateDetector
from detectors.stress_voice import StressVoiceDetector
from trackers.trackers import SugarWaterTracker
from firebase_utils import send_fcm_notification
from chatbot.health_ai_chatbot import HealthAIChatbot
from analysis.bmi_analyzer import calculate_bmi


# Initialize Flask app
app = Flask(__name__)
CORS(app)

# ==========================
#  Load ML Model Components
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
#  Initialize Other Modules
# ==========================
#diet_detector = DietPlateDetector()
stress_detector = StressVoiceDetector(model_path="backend/model/models/stress_model.pkl")
tracker = SugarWaterTracker()
chatbot = HealthAIChatbot()

# ==========================
#  Routes
# ==========================
@app.route('/')
def index():
    return "🌐 SpeedPT Backend - Running"

# ---------- Diabetes Prediction ----------
@app.route('/predict', methods=['POST'])
def predict():
    if model is None or scaler is None or meta is None:
        return jsonify({"error": "Model not loaded. Train and restart the server."}), 500

    data = request.get_json()
    if not data or "patient" not in data:
        return jsonify({"error": "Invalid input. 'patient' data missing."}), 400

    patient = data["patient"]
    df = pd.DataFrame([patient])

    try:
        X_scaled = scaler.transform(df)
        prob = model.predict_proba(X_scaled)[0][1]  # Probability for diabetic
        threshold = meta.get("threshold", 0.5)
        prediction = 1 if prob >= threshold else 0

        result = {
            "prediction": int(prediction),
            "probability": [round(1 - prob, 4), round(prob, 4)],
            "threshold_used": threshold,
            "model_name": meta.get("model_name", "Unknown"),
            "interpretation": "Diabetic" if prediction == 1 else "Not Diabetic"
        }
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500


# ---------- Diet Plate Detector ----------
# @app.route('/upload_food', methods=['POST'])
# def upload_food():
#     img = request.files.get('image')
#     patient_id = request.form.get('patient_id', 'unknown')
#     if not img:
#         return jsonify({"error": "no image provided"}), 400
#     result = diet_detector.analyze_image(img)
#     return jsonify(result), 200


# ---------- Stress Voice Detector ----------
@app.route('/voice_stress', methods=['POST'])
def voice_stress():
    audio = request.files.get('audio')
    patient_id = request.form.get('patient_id', 'unknown')
    if not audio:
        return jsonify({"error": "no audio provided"}), 400

    score = stress_detector.predict_stress(audio)
    if score > 0.75:
        send_fcm_notification(patient_id, "High stress detected", f"Stress score {score:.2f}")
    return jsonify({"stress_score": float(score)}), 200


# ---------- Tracker ----------


@app.route('/track', methods=['POST'])
def track():
    payload = request.get_json(force=True)
    tracker.log(payload)
    return jsonify({"status": "success"}), 200

@app.route('/track/logs', methods=['GET'])
def get_logs():
    logs = tracker.get_logs()
    return jsonify(logs), 200

#chatbot

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    user_message = data.get("message", "")
    bot_reply = chatbot.get_reply(user_message)
    return jsonify({"reply": bot_reply}), 200


#bmi 
@app.route('/bmi', methods=['POST'])
def bmi_analyzer():
    data = request.get_json()
    height = data.get('height')
    weight = data.get('weight')

    if not height or not weight:
        return jsonify({"error": "Height and weight are required"}), 400

    result = calculate_bmi(float(height), float(weight))
    return jsonify(result)



# ==========================
#  Main
# ==========================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
