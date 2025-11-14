import React, { useState } from "react";
import { BrowserRouter as Router, Routes, Route, useNavigate, useParams } from "react-router-dom";

import EntrepriseDetail from "./EntrepriseDetail";
import AdminDashboard from "./AdminDashboard";
import './App.css';

// Page Home avec recherche
function Home() {
  const [companyId, setCompanyId] = useState("");
  const [error, setError] = useState(null);
  const [status, setStatus] = useState(null);
  const navigate = useNavigate();

  const API_URL = "/entreprise/";

  const handleSearch = async () => {
    setError(null);
    setStatus(null);
    try {
      const response = await fetch(`${API_URL}${companyId}`);
      const data = await response.json();
      if(data.status === "en_cours"){
        setStatus("Scraping en cours...");
        pollStatus(companyId);
      } else {
        // Navigue vers page détail entreprise
        navigate(`/entreprise/${companyId}`);
      }
    } catch (e) {
      setError(e.message);
    }
  };

  const pollStatus = (numero) => {
    const interval = setInterval(async () => {
      const res = await fetch(`/entreprise/${numero}/status`);
      const stat = await res.json();
      if(stat.status === "disponible"){
        clearInterval(interval);
        navigate(`/entreprise/${numero}`);
      } else if(stat.status === 'echec'){
        clearInterval(interval);
        setError("Le scraping a échoué");
        setStatus(null);
      } else {
        setStatus(`Progression: ${stat.progress}%`);
      }
    }, 3000);
  };

  return (
    <div className="container">
      <h1>Rechercher une entreprise</h1>
      <div className="search-bar">
        <input
          type="text"
          value={companyId}
          placeholder="Numéro entreprise"
          onChange={(e) => setCompanyId(e.target.value)}
        />
        <button onClick={handleSearch}>Rechercher</button>
      </div>
      {status && <p className="status-text">{status}</p>}
      {error && <p className="error">{error}</p>}
    </div>
  );
}

// Page détail entreprise par URL dynamique
function EntrepriseDetailPage() {
  const { numero } = useParams();
  const [data, setData] = useState(null);
  const [error, setError] = useState(null);

  React.useEffect(() => {
    fetch(`/entreprise/${numero}`)
      .then(res => {
        if(!res.ok) throw new Error("Entreprise non trouvée");
        return res.json();
      })
      .then(setData)
      .catch(setError);
  }, [numero]);

  if(error) return <p className="error">{error.message}</p>;
  if(!data) return <p>Chargement...</p>;

  return <EntrepriseDetail data={data} />;
}



export default function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/entreprise/:numero" element={<EntrepriseDetailPage />} />
        <Route path="/admin" element={<AdminDashboard />} />
      </Routes>
    </Router>
  );
}
