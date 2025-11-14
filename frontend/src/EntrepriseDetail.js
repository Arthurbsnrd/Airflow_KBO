import React from "react";
import './App.css';

export default function EntrepriseDetail({ data }) {
  return (
    <div className="details-container">
      <h2>{data.name || data.EnterpriseNumber}</h2>
      <p><strong>SIREN: </strong>{data.siren || data.EnterpriseNumber}</p>
      <p><strong>Adresse: </strong>{data.address || "Non renseignée"}</p>
      <p><strong>Activité: </strong>{data.activity || "Non renseignée"}</p>

      <div className="details-section">
        <h3>Informations juridiques</h3>
        <p><strong>Statut juridique: </strong>{data.legalStatus || "Inconnue"}</p>
      </div>

      <div className="details-section">
        <h3>Dirigeants</h3>
        <ul className="list-disc list-inside">
          {data.dirigeants && data.dirigeants.length ? (
            data.dirigeants.map((dir, index) => (
              <li key={index}>{dir.name} - {dir.role}</li>
            ))
          ) : (
            <li>Aucun dirigeant renseigné</li>
          )}
        </ul>
      </div>

      <div className="details-section">
        <h3>Documents</h3>
        <ul className="list-disc list-inside">
          {data.documents && data.documents.length ? (
            data.documents.map((doc, index) => (
              <li key={index}>
                <a href={doc.link} target="_blank" rel="noopener noreferrer">{doc.title}</a>
              </li>
            ))
          ) : (
            <li>Aucun document disponible</li>
          )}
        </ul>
      </div>

      <div className="details-section">
        <h3>Liens</h3>
        <ul className="list-disc list-inside">
          {data.liens && data.liens.length ? (
            data.liens.map((lien, index) => (
              <li key={index}>{lien.entreprise} - {lien.type}</li>
            ))
          ) : (
            <li>Aucun lien disponible</li>
          )}
        </ul>
      </div>
    </div>
  );
}
