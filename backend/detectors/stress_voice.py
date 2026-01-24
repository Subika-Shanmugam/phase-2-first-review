import numpy as np
import librosa
import joblib
import tempfile
import os

class StressVoiceDetector:
    def __init__(self, model_path=None):
        self.model = None
        if model_path and os.path.exists(model_path):
            try:
                self.model = joblib.load(model_path)
            except Exception:
                self.model = None

    def extract_features(self, audio_bytes, sr=22050):
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=True) as tmp:
            tmp.write(audio_bytes)
            tmp.flush()
            y, sr = librosa.load(tmp.name, sr=sr)
        mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        mfcc_mean = np.mean(mfcc, axis=1)
        rmse = np.mean(librosa.feature.rms(y=y))
        zcr = np.mean(librosa.feature.zero_crossing_rate(y))
        features = np.concatenate([mfcc_mean, [rmse, zcr]])
        return features

    def predict_stress(self, file_storage):
        audio_bytes = file_storage.read()
        feats = self.extract_features(audio_bytes)
        if self.model:
            score = float(self.model.predict_proba([feats])[0][1])
        else:
            # heuristic: normalize rmse to [0,1]
            rmse = feats[-2]
            score = float(min(1.0, rmse*10))
        return score
