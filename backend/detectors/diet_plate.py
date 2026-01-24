# backend/detectors/diet_plate.py
import os
import io
import numpy as np
from PIL import Image
import tensorflow as tf
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

# paths (adjust if you used different output_dir)
BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "model")
ARTIFACT_DIR = os.path.join(BASE_DIR, "food101_artifacts")
MODEL_PATH = os.path.join(ARTIFACT_DIR, "food101_model")
LABELS_PATH = os.path.join(ARTIFACT_DIR, "food101_labels.npy")
CALORIE_DB_PATH = os.path.join(BASE_DIR, "calorie_db.py")  # module

# try load calorie DB
try:
    from model.calorie_db import CALORIE_DB
except Exception:
    CALORIE_DB = {}

class DietPlateDetector:
    def __init__(self):
        # Load model and labels
        if not os.path.exists(MODEL_PATH) or not os.path.exists(LABELS_PATH):
            raise FileNotFoundError("Food-101 model or labels not found. Run the training script first.")
        print("🍽️ Loading Food-101 model from:", MODEL_PATH)
        self.model = tf.keras.models.load_model(MODEL_PATH)
        self.labels = np.load(LABELS_PATH, allow_pickle=True).tolist()
        print("✅ Food-101 model loaded. Classes:", len(self.labels))

    def _preprocess(self, pil_img, img_size=(224,224)):
        pil_img = pil_img.resize(img_size)
        x = image.img_to_array(pil_img)
        x = np.expand_dims(x, axis=0)
        x = preprocess_input(x)
        return x

    def analyze_image(self, file_storage, top_k=5):
        """
        file_storage: werkzeug FileStorage from Flask request.files['image']
        Returns dict with detected foods and calorie estimates.
        """
        try:
            img_bytes = file_storage.read()
            pil = Image.open(io.BytesIO(img_bytes)).convert("RGB")
            x = self._preprocess(pil, img_size=(224,224))

            preds = self.model.predict(x)[0]  # shape: (num_classes,)
            top_idx = preds.argsort()[-top_k:][::-1]

            detected = []
            total_cal = 0
            for idx in top_idx:
                label = str(self.labels[idx])
                score = float(preds[idx])

                # normalize label key for calorie lookup (many food101 labels use underscores)
                key = label.lower().replace(" ", "_")

                calories = None
                # direct lookup
                if key in CALORIE_DB:
                    calories = CALORIE_DB[key]
                else:
                    # try approximate token match
                    for k in CALORIE_DB.keys():
                        if k in key or key in k:
                            calories = CALORIE_DB[k]
                            break

                detected.append({
                    "label": label,
                    "confidence": score,
                    "calories": int(calories) if calories is not None else None
                })
                if calories:
                    total_cal += int(calories)

            result = {
                "detected_items": detected,
                "total_calories": total_cal,
                "summary": f"Estimated total calories: {total_cal} kcal"
            }
            return result

        except Exception as e:
            return {"error": str(e)}
