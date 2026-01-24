import React, { useState, useEffect } from "react";
import axios from "axios";

function BMIAnalyzer() {
  const [height, setHeight] = useState("");
  const [weight, setWeight] = useState("");
  const [result, setResult] = useState(null);
  const userName = localStorage.getItem("userName");

  useEffect(() => {
    if (userName) {
      const savedResult = localStorage.getItem(`user_bmi_${userName}`);
      if (savedResult) setResult(JSON.parse(savedResult));
    }
  }, [userName]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post("http://127.0.0.1:5000/bmi", { height, weight });
      setResult(res.data);
      localStorage.setItem(`user_bmi_${userName}`, JSON.stringify(res.data));
    } catch (error) {
      alert("Server not responding. Check backend connection.");
    }
  };

  return (
    <div className="bmi-container" style={{ padding: "20px", textAlign: "center" }}>
      <h2>🧮 BMI & Health Analyzer</h2>
      <form onSubmit={handleSubmit}>
        <input type="number" placeholder="Height (cm)" value={height} onChange={(e) => setHeight(e.target.value)} required />
        <input type="number" placeholder="Weight (kg)" value={weight} onChange={(e) => setWeight(e.target.value)} required />
        <button type="submit">Analyze</button>
      </form>

      {result && (
        <div>
          <h3>Your BMI: {result.bmi}</h3>
          <p><b>Status:</b> {result.category}</p>
          <p><em>{result.advice}</em></p>
        </div>
      )}
    </div>
  );
}

export default BMIAnalyzer;
