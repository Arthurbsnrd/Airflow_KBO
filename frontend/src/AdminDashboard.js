import React, { useEffect, useState } from "react";
import './App.css';

export default function AdminDashboard() {
  const [stats, setStats] = useState(null);

  useEffect(() => {
    fetch("/admin/stats")
      .then(res => res.json())
      .then(setStats);
  }, []);

  if(!stats) return <p>Chargement des statistiques...</p>;

  return (
    <div className="container">
      <h1>Dashboard Admin</h1>
      <ul>
        <li>Entreprises scrappées : {stats.nb_scrappes}</li>
        <li>En file : {stats.nb_en_file}</li>
        <li>Échecs : {stats.nb_echecs}</li>
        <li>% validées : {stats.pourcentage_valides} %</li>
      </ul>
      {/* Ajoute plus d’éléments : graphs, IP table, actions admin */}
    </div>
  );
}
