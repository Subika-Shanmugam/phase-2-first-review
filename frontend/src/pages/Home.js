import React from "react";
import { useNavigate } from "react-router-dom";
import "../App.css";

export default function Home() {
  const navigate = useNavigate();

  return (
    <div className="home-container">
      <h1>🌐 SpeedPT Health Platform</h1>
      <p>Empower your health journey with smart tools 💛</p>

      <div className="button-grid">
        <button onClick={() => navigate("/diabetes")}>🩺 Diabetes Detector</button>
        <button onClick={() => navigate("/tracker")}>📊 Health Tracker</button>
        <button onClick={() => navigate("/chatbot")}>💬 Health Chatbot</button>
        <button onClick={() => navigate("/bmi")}>🧮 BMI Analyzer</button>
        <button onClick={() => navigate("/waterreminder")}>💧 Smart Water Reminder</button>
        <button onClick={() => navigate("/dashboard")}>🏥 Patient Dashboard</button>
      </div>
    </div>
  );
}
