import React, {useState} from 'react';
import API from '../api';

export default function StressVoice() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  async function handleSend() {
    if (!file) return alert('Choose a voice file (.wav)');
    setLoading(true);
    const fd = new FormData();
    fd.append('audio', file);
    fd.append('patient_id', 'p1');
    try {
      const r = await API.post('/voice_stress', fd, { headers: {'Content-Type': 'multipart/form-data'}});
      setResult(r.data);
    } catch (err) {
      alert('Upload failed');
    } finally { setLoading(false) }
  }

  return (
    <div className="card">
      <h2>Stress Voice Detector</h2>
      <input type="file" accept="audio/*" onChange={e=>setFile(e.target.files[0])} />
      <button onClick={handleSend} disabled={loading}>{loading ? 'Analyzing...' : 'Analyze Stress'}</button>
      {result && <pre>{JSON.stringify(result,null,2)}</pre>}
      <p>Stress factor feeds into ML Prediction Engine (PPT).</p>
    </div>
  );
}
