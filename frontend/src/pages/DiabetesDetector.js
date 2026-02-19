import React, { useState } from "react";
import API from "../api";
import "../App.css";

import { db } from "../firebase";
import { collection, addDoc, serverTimestamp } from "firebase/firestore";

export default function DiabetesDetector() {
  const [form, setForm] = useState({
    Pregnancies: "",
    Glucose: "",
    BloodPressure: "",
    SkinThickness: "",
    Insulin: "",
    BMI: "",
    DiabetesPedigreeFunction: "",
    Age: "",
  });

  const [result, setResult] = useState(null);
  const [explanation, setExplanation] = useState(null);
  const [loading, setLoading] = useState(false);

  const userName = localStorage.getItem("userName");

  function handleChange(e) {
    setForm({ ...form, [e.target.name]: e.target.value });
  }

  async function handleSubmit() {
    if (Object.values(form).some((val) => val === "")) {
      alert("Please fill all fields before detecting.");
      return;
    }

    setLoading(true);
    try {
      // 1️⃣ Call backend explainable AI API
      const response = await API.post("/explain", { patient: form });

      // 2️⃣ Show result in UI
      setResult(response.data);
      setExplanation(response.data);

      // 3️⃣ Save to Firebase (CLOUD STORAGE)
      await addDoc(collection(db, "diabetes_results"), {
        user: userName,
        prediction: response.data.prediction,
        probability: response.data.probability,
        top_factors: response.data.top_factors,
        createdAt: serverTimestamp(),
      });

      // 4️⃣ (Optional) Save locally as backup
      localStorage.setItem(
        `user_diabetes_${userName}`,
        JSON.stringify(response.data)
      );
    } catch (error) {
      alert("Server Error: " + error.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="card">
      <h2>🩺 Diabetes Detector</h2>
      <p>Enter details to check for diabetes.</p>

      <div className="form-grid">
        {Object.keys(form).map((key) => (
          <div className="form-row" key={key}>
            <label>{key}</label>
            <input
              type="number"
              name={key}
              value={form[key]}
              onChange={handleChange}
              placeholder={`Enter ${key}`}
            />
          </div>
        ))}
      </div>

      <button onClick={handleSubmit} disabled={loading}>
        {loading ? "Detecting..." : "Detect Diabetes"}
      </button>

      {result && (
        <div className="result-box">
          <h3>
            {result.prediction === 1 ? "⚠️ Diabetic" : "✅ Not Diabetic"}
          </h3>
          <p>
            <b>Probability:</b> {JSON.stringify(result.probability)}
          </p>
        </div>
      )}

      {explanation && (
        <div className="result-box">
          <h4>🧠 Explainable AI Insight</h4>
          <p>{explanation.explanation}</p>
          <ul>
            {explanation.top_factors.map((f, idx) => (
              <li key={idx}>
                <b>{f.feature}</b> : {f.importance}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
