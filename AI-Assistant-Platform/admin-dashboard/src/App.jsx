import React, { useState } from "react";

export default function App() {
  const [greeting, setGreeting] = useState("Hello! Welcome to the Chatbot Admin Panel");
  const [sampleResp, setSampleResp] = useState("Hello! How can I help you today?");
  const [saved, setSaved] = useState(false);

  function saveChanges() {
    // NOTE: For demo only — no backend. In real app you'd POST to server.
    setSaved(true);
    setTimeout(()=>setSaved(false), 2000);
  }

  return (
    <div style={{padding:24,fontFamily:'Arial, sans-serif',background:'#0f1724',minHeight:'100vh',color:'#e6f3fb'}}>
      <h1>Chatbot Admin Panel</h1>
      <div style={{marginTop:12}}>
        <label>Greeting preview</label><br/>
        <input value={greeting} onChange={e=>setGreeting(e.target.value)} style={{width:'100%',padding:8,borderRadius:6,marginTop:6}} />
        <p style={{color:'#9aa4b2'}}>Preview: <strong>{greeting}</strong></p>
      </div>

      <div style={{marginTop:12}}>
        <label>Sample response for greeting intent</label><br/>
        <input value={sampleResp} onChange={e=>setSampleResp(e.target.value)} style={{width:'100%',padding:8,borderRadius:6,marginTop:6}} />
      </div>

      <div style={{marginTop:12}}>
        <button onClick={saveChanges} style={{padding:'8px 14px',borderRadius:6,background:'#7dd3fc',border:'none',fontWeight:700}}>Save changes</button>
        {saved && <span style={{marginLeft:12,color:'#7dd3fc'}}>Saved (demo)</span>}
      </div>

      <div style={{marginTop:30,color:'#9aa4b2'}}>
        <h3>Notes</h3>
        <p>This is a minimal React admin UI. To make it functional you must add a backend endpoint to receive updates and persist intents.json (or store on a DB / GitHub).</p>
      </div>
    </div>
  );
}
