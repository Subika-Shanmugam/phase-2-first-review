import React, { useState, useEffect, useRef } from "react";
import "../App.css";

export default function WaterReminder() {
  const [goal, setGoal] = useState(2000);
  const [interval, setIntervalMinutes] = useState(60);
  const [intake, setIntake] = useState(0);
  const [running, setRunning] = useState(false);
  const userName = localStorage.getItem("userName");
  const reminderRef = useRef(null);

  useEffect(() => {
    const saved = localStorage.getItem(`user_water_${userName}`);
    if (saved) {
      const parsed = JSON.parse(saved);
      setGoal(parsed.goal);
      setIntake(parsed.intake);
    }
  }, [userName]);

  useEffect(() => {
    if (running) {
      reminderRef.current = setInterval(() => {
        alert("💧 Time to drink some water! Stay hydrated!");
      }, interval * 60 * 1000);
    } else {
      clearInterval(reminderRef.current);
    }
    return () => clearInterval(reminderRef.current);
  }, [running, interval]);

  const addWater = (amount) => {
    const updatedIntake = intake + amount;
    setIntake(updatedIntake);
    localStorage.setItem(
      `user_water_${userName}`,
      JSON.stringify({ goal, intake: updatedIntake, status: updatedIntake >= goal ? "✅ Goal achieved" : "💧 Keep hydrating" })
    );
  };

  const stopDay = () => {
    setRunning(false);
    clearInterval(reminderRef.current);
    const status = intake >= goal ? "✅ Goal achieved" : "💧 Try to reach your goal";
    localStorage.setItem(`user_water_${userName}`, JSON.stringify({ goal, intake, status }));
    alert(status);
    setIntake(0);
  };

  return (
    <div className="page-container">
      <h1>💧 Smart Water Intake Reminder</h1>
      <p>Track and get reminders to stay hydrated.</p>

      <div className="card">
        <label>Set Daily Goal (ml):</label>
        <input type="number" value={goal} onChange={(e) => setGoal(Number(e.target.value))} />

        <label>Reminder Interval (minutes):</label>
        <input type="number" value={interval} onChange={(e) => setIntervalMinutes(Number(e.target.value))} />

        {!running ? <button onClick={() => setRunning(true)}>🚀 Start Day</button> : <button onClick={stopDay}>🛑 Stop Day</button>}

        <div className="water-log">
          <h3>Current Intake: {intake} ml / {goal} ml</h3>
          <button onClick={() => addWater(250)}>+250 ml</button>
          <button onClick={() => addWater(500)}>+500 ml</button>
        </div>
      </div>
    </div>
  );
}
