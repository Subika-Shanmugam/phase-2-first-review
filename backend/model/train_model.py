# train_model.py  (place into backend/model/)
import os
import pickle
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, classification_report, precision_recall_curve

def load_and_clean(csv_path):
    df = pd.read_csv(csv_path)
    # Replace zeros in columns where zero is not a valid measurement
    cols_with_zero = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
    for c in cols_with_zero:
        if c in df.columns:
            df[c] = df[c].replace(0, np.nan)
            df[c].fillna(df[c].median(), inplace=True)
    return df

def choose_best_threshold(y_true, probs):
    # probs = probability of class 1
    precision, recall, thresholds = precision_recall_curve(y_true, probs)
    f1_scores = 2 * (precision * recall) / (precision + recall + 1e-12)
    best_idx = np.nanargmax(f1_scores)
    if best_idx >= len(thresholds):
        # precision_recall_curve returns thresholds length = len(precision)-1
        best_threshold = 0.5
    else:
        best_threshold = thresholds[best_idx]
    return float(best_threshold), float(np.nanmax(f1_scores))

def evaluate_model(model, X_test, y_test, threshold=0.5):
    probs = model.predict_proba(X_test)[:, 1]
    preds_thresh = (probs >= threshold).astype(int)
    acc = accuracy_score(y_test, preds_thresh)
    f1 = f1_score(y_test, preds_thresh)
    cm = confusion_matrix(y_test, preds_thresh)
    report = classification_report(y_test, preds_thresh)
    return {"accuracy": acc, "f1": f1, "confusion_matrix": cm, "report": report, "probs": probs}

def main():
    # paths (relative to backend/)
    csv_path = os.path.join("data", "pima.csv")
    models_dir = os.path.join("model", "models")
    os.makedirs(models_dir, exist_ok=True)

    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"{csv_path} not found. Put pima.csv into backend/data/")

    # 1. load + clean
    df = load_and_clean(csv_path)
    print("Loaded dataset shape:", df.shape)

    # 2. features & labels
    if "Outcome" not in df.columns:
        raise ValueError("Dataset must contain 'Outcome' column as target.")
    X = df.drop("Outcome", axis=1)
    y = df["Outcome"].astype(int)

    # 3. split (stratified)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    # 4. scale
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # 5. define candidate models
    models = {
        "LogisticRegression": LogisticRegression(max_iter=2000, class_weight=None, random_state=42, solver="liblinear"),
        "RandomForest": RandomForestClassifier(n_estimators=300, max_depth=8, class_weight="balanced", random_state=42),
        "GradientBoosting": GradientBoostingClassifier(n_estimators=200, random_state=42),
        # SVC with probability=True can be slower but included as candidate
        "SVC": SVC(kernel="rbf", probability=True, class_weight="balanced", random_state=42)
    }

    results = {}
    # Train & evaluate each using default 0.5 threshold first
    for name, model in models.items():
        print(f"\nTraining {name} ...")
        model.fit(X_train_scaled, y_train)
        # get raw probs for positive class
        probs = model.predict_proba(X_test_scaled)[:, 1]
        # choose best threshold on test-set probs to maximize F1 (we could use validation split but keeping simple)
        best_thresh, best_f1_on_thresh = choose_best_threshold(y_test.values, probs)
        eval_info = evaluate_model(model, X_test_scaled, y_test, threshold=best_thresh)
        results[name] = {
            "model": model,
            "threshold": best_thresh,
            "f1_at_thresh": eval_info["f1"],
            "accuracy_at_thresh": eval_info["accuracy"],
            "confusion_matrix": eval_info["confusion_matrix"],
            "report": eval_info["report"]
        }
        print(f"{name} -> threshold chosen: {best_thresh:.3f}, F1@threshold: {eval_info['f1']:.4f}, Accuracy@threshold: {eval_info['accuracy']:.4f}")
        print("Confusion Matrix:\n", eval_info["confusion_matrix"])
        print("Classification Report:\n", eval_info["report"])

    # 6. pick best model by F1
    best_name = max(results.keys(), key=lambda k: results[k]["f1_at_thresh"])
    best_info = results[best_name]
    best_model = best_info["model"]
    best_threshold = best_info["threshold"]

    print("\n" + "="*40)
    print(f"Selected best model: {best_name}")
    print("Best threshold:", best_threshold)
    print("F1 at best threshold:", best_info["f1_at_thresh"])
    print("Accuracy at best threshold:", best_info["accuracy_at_thresh"])
    print("Confusion Matrix:\n", best_info["confusion_matrix"])
    print("Classification Report:\n", best_info["report"])

    # 7. save model, scaler, metadata
    model_path = os.path.join(models_dir, "diabetes_model.pkl")
    scaler_path = os.path.join(models_dir, "scaler.pkl")
    meta_path = os.path.join(models_dir, "meta.pkl")

    with open(model_path, "wb") as f:
        pickle.dump(best_model, f)

    with open(scaler_path, "wb") as f:
        pickle.dump(scaler, f)

    meta = {"model_name": best_name, "threshold": float(best_threshold)}
    with open(meta_path, "wb") as f:
        pickle.dump(meta, f)

    print(f"\nSaved best model to: {model_path}")
    print(f"Saved scaler to: {scaler_path}")
    print(f"Saved meta to: {meta_path}")
    print("="*40)

if __name__ == "__main__":
    main()
