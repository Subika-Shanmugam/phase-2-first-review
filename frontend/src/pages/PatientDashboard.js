import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { PieChart, Pie, Cell, Tooltip, Legend, ResponsiveContainer } from "recharts";


export default function PatientDashboard() {
  const navigate = useNavigate();
  const [name, setName] = useState("");

  const [bmiData, setBmiData] = useState(null);
  const [diabetesData, setDiabetesData] = useState(null);
  const [trackerData, setTrackerData] = useState([]);
  const [waterData, setWaterData] = useState(null);

  const COLORS = ["#82ca9d", "#8884d8", "#ffc658", "#ff6b6b"];

  useEffect(() => {
    const storedName = localStorage.getItem("userName");
    if (!storedName) {
      navigate("/login");
      return;
    }

    setName(storedName);
    const bmi = localStorage.getItem(`user_bmi_${storedName}`);
    const diabetes = localStorage.getItem(`user_diabetes_${storedName}`);
    const tracker = localStorage.getItem(`user_tracker_${storedName}`);
    const water = localStorage.getItem(`user_water_${storedName}`);

    if (bmi) setBmiData(JSON.parse(bmi));
    if (diabetes) setDiabetesData(JSON.parse(diabetes));
    if (tracker) setTrackerData(JSON.parse(tracker));
    if (water) setWaterData(JSON.parse(water));
  }, [navigate]);

  const handleLogout = () => {
    localStorage.removeItem("userName");
    navigate("/login");
  };

  // Charts data
  const waterProgress = waterData
    ? [
        { name: "Consumed", value: waterData.intake },
        { name: "Remaining", value: Math.max(waterData.goal - waterData.intake, 0) },
      ]
    : [];

  const diabetesProb = diabetesData
    ? [
        { name: "Diabetic Probability", value: diabetesData.probability[1] * 100 },
        { name: "Non-Diabetic Probability", value: diabetesData.probability[0] * 100 },
      ]
    : [];

  return (
    <div className="dashboard-container" style={{ padding: "30px" }}>
      <h1>👋 Hello, {name}!</h1>
      <p>Your Personalized Health Insights Dashboard 💛</p>

      <div
        className="dashboard-grid"
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(300px, 1fr))",
          gap: "20px",
          marginTop: "30px",
        }}
      >
        {/* BMI Card */}
        <div className="summary-card" style={{ background: "#fdf4ff", padding: "20px", borderRadius: "15px" }}>
          <h3>🧮 BMI Summary</h3>
          {bmiData ? (
            <>
              <h2>{bmiData.bmi}</h2>
              <p><b>Category:</b> {bmiData.category}</p>
              <p><em>{bmiData.advice}</em></p>
            </>
          ) : (
            <p>No BMI data yet.</p>
          )}
        </div>

        {/* Water Goal Pie Chart */}
        <div className="summary-card" style={{ background: "#e6fffa", padding: "20px", borderRadius: "15px" }}>
          <h3>💧 Water Goal Progress</h3>
          {waterData ? (
            <ResponsiveContainer width="100%" height={200}>
              <PieChart>
                <Pie data={waterProgress} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={70} label>
                  {waterProgress.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip />
                <Legend />
              </PieChart>
            </ResponsiveContainer>
          ) : (
            <p>No water data yet.</p>
          )}
        </div>

        {/* Diabetes Probability */}
        <div className="summary-card" style={{ background: "#fffbea", padding: "20px", borderRadius: "15px" }}>
          <h3>🩺 Diabetes Probability</h3>
          {diabetesData ? (
            <ResponsiveContainer width="100%" height={200}>
              <PieChart>
                <Pie data={diabetesProb} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={70} label>
                  {diabetesProb.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip />
                <Legend />
              </PieChart>
            </ResponsiveContainer>
          ) : (
            <p>No diabetes test results yet.</p>
          )}
        </div>

        {/* Tracker Summary */}
        <div className="summary-card" style={{ background: "#f0f9ff", padding: "20px", borderRadius: "15px" }}>
          <h3>📊 Health Tracker</h3>
          {trackerData.length > 0 ? (
            <>
              <p><b>Logs Recorded:</b> {trackerData.length}</p>
              <p><b>Last Entry:</b> {trackerData[trackerData.length - 1].date}</p>
              <p>{trackerData[trackerData.length - 1].note}</p>
            </>
          ) : (
            <p>No logs recorded yet.</p>
          )}
        </div>
      </div>

      <div className="button-grid" style={{ marginTop: "40px" }}>
        <button onClick={() => navigate("/diabetes")}>🩺 Diabetes Detector</button>
        <button onClick={() => navigate("/tracker")}>📊 Health Tracker</button>
        <button onClick={() => navigate("/chatbot")}>💬 Health Chatbot</button>
      </div>

      <button className="logout-btn" onClick={handleLogout} style={{ marginTop: "30px" }}>
        🚪 Logout
      </button>
    </div>
  );
}
