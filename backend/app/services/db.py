def get_entreprise_from_db(numero):
    entreprises = {
        "0203430576": {
            "numero": "0203430576",
            "nom": "Acme SA",
            "adresse": "123 Rue Exemple, Bruxelles",
            "activite": "Informatique",
            "forme_juridique": "Société Anonyme",
            "capital_social": "100000 EUR",
            "dirigeants": [
                {"nom": "Jean Dupont", "qualification": "CEO"},
                {"nom": "Marie Curie", "qualification": "CFO"}
            ],
            "documents": [
                {"titre": "Statuts", "lien": "https://example.com/statuts.pdf"},
                {"titre": "Rapport Annuel", "lien": "https://example.com/rapport.pdf"}
            ],
            "liens": [
                {"entreprise": "Entreprise B", "type": "Fusion"},
                {"entreprise": "Entreprise C", "type": "Filiale"}
            ]
        }
    }
    return entreprises.get(numero)

def insert_entreprise_db(data):
    # Placeholder : insertion à faire dans MongoDB ou PostgreSQL
    pass
