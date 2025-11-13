import React, { useState, useEffect } from 'react';

function App() {
  const [numero, setNumero] = useState('');
  const [result, setResult] = useState(null);

  const searchEntreprise = async () => {
    if (!numero) return;
    const res = await fetch(`http://localhost:8000/entreprise/${numero}`);
    const data = await res.json();
    setResult(data);
  };

  useEffect(() => {
    if (result?.status === 'en_cours') {
      // polling toutes les 5s
      const interval = setInterval(async () => {
        const res = await fetch(`http://localhost:8000/entreprise/${numero}/status`);
        const status = await res.json();
        setResult(prev => ({ ...prev, progress: status.progression }));
        if (status.progression >= 100) clearInterval(interval);
      }, 5000);
      return () => clearInterval(interval);
    }
  }, [result, numero]);

  return (
    <div style={{ padding: 20 }}>
      <h1>Recherche Entreprise KBO</h1>
      <input value={numero} onChange={e => setNumero(e.target.value)} placeholder="Numéro d'entreprise" />
      <button onClick={searchEntreprise}>Rechercher</button>

      {result && (
        <div style={{ marginTop: 20 }}>
          <h2>Status: {result.status}</h2>
          {result.status === 'disponible' && <pre>{JSON.stringify(result.data, null, 2)}</pre>}
          {result.status === 'en_cours' && <p>Progression : {result.progress || 0}%</p>}
        </div>
      )}
    </div>
  );
}

export default App;
