// App.js
import React from "react";
import { Routes, Route, Link } from "react-router-dom";
import Home from "./pages/Home";
import DietDetector from "./pages/DietDetector";
import StressVoice from "./pages/StressVoice";
import Tracker from "./pages/Tracker";
import HealthChatbot from "./pages/HealthChatbot";
import DiabetesDetector from "./pages/DiabetesDetector";
import BMIAnalyzer from "./pages/BMIAnalyzer";
import WaterReminder from "./pages/WaterReminder";
import PatientDashboard from "./pages/PatientDashboard";
import Login from "./pages/Login";
import Register from "./pages/Register";

import "./App.css";

export default function App() {
  return (
    <div>
      {/* 🔹 Navbar */}
      <nav className="navbar">
        <h2>SpeedPT - Smart Health Portal</h2>
        <div className="nav-links">
          <Link to="/home">Home</Link>
          <Link to="/diabetes">Diabetes Detector</Link>
          <Link to="/tracker">Tracker</Link>
          <Link to="/chatbot">Chatbot</Link>
          <Link to="/bmi">BMI Analyzer</Link>
          <Link to="/waterreminder">Water Reminder</Link>
          <Link to="/dashboard">Dashboard</Link>
        </div>
      </nav>

      {/* 🔹 Page Routes */}
      <main className="content">
        <Routes>
  <Route path="/" element={<Login />} />
  <Route path="/login" element={<Login />} />
  <Route path="/register" element={<Register />} />
  <Route path="/home" element={<Home />} />
  <Route path="/diabetes" element={<DiabetesDetector />} />
  <Route path="/tracker" element={<Tracker />} />
  <Route path="/chatbot" element={<HealthChatbot />} />
  <Route path="/bmi" element={<BMIAnalyzer />} />
  <Route path="/waterreminder" element={<WaterReminder />} />
  <Route path="/dashboard" element={<PatientDashboard />} />
</Routes>

      </main>
    </div>
  );
}
