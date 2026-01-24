import React, { useState, useEffect } from "react";
import "../App.css";

export default function Tracker() {
  const [note, setNote] = useState("");
  const [logs, setLogs] = useState([]);
  const userName = localStorage.getItem("userName");

  useEffect(() => {
    const savedLogs = localStorage.getItem(`user_tracker_${userName}`);
    if (savedLogs) {
      setLogs(JSON.parse(savedLogs));
    }
  }, [userName]);

  const handleAddLog = () => {
    if (!note.trim()) {
      alert("Please enter a health note before adding.");
      return;
    }

    const newLog = { date: new Date().toLocaleString(), note };
    const updatedLogs = [...logs, newLog];
    setLogs(updatedLogs);
    localStorage.setItem(`user_tracker_${userName}`, JSON.stringify(updatedLogs));
    setNote("");
  };

  return (
    <div className="tracker-container" style={{ padding: "20px" }}>
      <h2>📊 Health Tracker</h2>
      <p>Track your daily health activities and progress here 💛</p>

      <textarea
        value={note}
        onChange={(e) => setNote(e.target.value)}
        placeholder="Enter your daily health note..."
        rows="4"
        style={{ width: "80%", padding: "10px", margin: "10px 0" }}
      />
      <br />
      <button onClick={handleAddLog}>Add Log</button>

      <h3 style={{ marginTop: "20px" }}>🧾 Your Logs</h3>
      {logs.length === 0 ? (
        <p>No logs yet. Start adding your first one!</p>
      ) : (
        <ul style={{ textAlign: "left", width: "80%", margin: "auto" }}>
          {logs.map((log, index) => (
            <li key={index} style={{ marginBottom: "10px", background: "#f4f4ff", padding: "10px", borderRadius: "8px" }}>
              <strong>{log.date}</strong>
              <p>{log.note}</p>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
