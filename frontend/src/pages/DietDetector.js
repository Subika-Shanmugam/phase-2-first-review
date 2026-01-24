import React, {useState} from 'react';
import API from '../api';

export default function DietDetector() {
  const [file, setFile] = useState(null);
  const [res, setRes] = useState(null);
  const [loading, setLoading] = useState(false);

  async function handleUpload() {
    if (!file) return alert('Choose an image first');
    setLoading(true);
    const fd = new FormData();
    fd.append('image', file);
    fd.append('patient_id','p1');
    try {
      const r = await API.post('/upload_food', fd, { headers: {'Content-Type': 'multipart/form-data'} });
      setRes(r.data);
    } catch (err) {
      alert('Upload failed: ' + (err.response?.data?.error || err.message));
    } finally { setLoading(false) }
  }

  return (
    <div className="card">
      <h2>Diet Plate Detector</h2>
      <input type="file" accept="image/*" onChange={e=>setFile(e.target.files[0])} />
      <button onClick={handleUpload} disabled={loading}>{loading ? 'Analyzing...' : 'Analyze'}</button>
      {res && <pre style={{textAlign:"left"}}>{JSON.stringify(res, null, 2)}</pre>}
      <p>Uses Google Cloud Vision in backend.</p>
    </div>
  );
}
