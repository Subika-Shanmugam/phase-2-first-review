import React, { useState } from "react";
import axios from "axios";
import "../App.css"; // optional, if you have global styling

export default function HealthChatbot() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  const sendMessage = async () => {
    if (!input.trim()) return;

    const newMessages = [...messages, { sender: "user", text: input }];
    setMessages(newMessages);
    setInput("");

    try {
      const res = await axios.post("http://127.0.0.1:5000/chat", { message: input });
      const reply = res.data.reply;
      setMessages([...newMessages, { sender: "bot", text: reply }]);
    } catch (error) {
      setMessages([...newMessages, { sender: "bot", text: "⚠️ Server not responding." }]);
    }
  };

  return (
    <div className="chatbot-container" style={{ textAlign: "center", padding: "20px" }}>
      <h1>🩺 Health Chatbot</h1>
      <p>Ask any health-related question below.</p>

      <div
        className="chat-box"
        style={{
          width: "80%",
          height: "400px",
          margin: "20px auto",
          backgroundColor: "#f9f9f9",
          border: "1px solid #ccc",
          borderRadius: "10px",
          overflowY: "auto",
          padding: "10px",
        }}
      >
        {messages.map((msg, index) => (
          <div
            key={index}
            style={{
              textAlign: msg.sender === "user" ? "right" : "left",
              margin: "8px 0",
            }}
          >
            <span
              style={{
                display: "inline-block",
                backgroundColor: msg.sender === "user" ? "#b3e5fc" : "#c8e6c9",
                color: "#000",
                padding: "8px 12px",
                borderRadius: "10px",
                maxWidth: "70%",
              }}
            >
              {msg.text}
            </span>
          </div>
        ))}
      </div>

      <div style={{ display: "flex", justifyContent: "center" }}>
        <input
          type="text"
          value={input}
          placeholder="Ask about health..."
          onChange={(e) => setInput(e.target.value)}
          style={{
            width: "60%",
            padding: "10px",
            borderRadius: "8px 0 0 8px",
            border: "1px solid #ccc",
          }}
        />
        <button
          onClick={sendMessage}
          style={{
            backgroundColor: "#4CAF50",
            color: "white",
            border: "none",
            padding: "10px 20px",
            borderRadius: "0 8px 8px 0",
            cursor: "pointer",
          }}
        >
          Send
        </button>
      </div>
    </div>
  );
}
