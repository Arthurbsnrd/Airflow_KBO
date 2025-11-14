def get_stats():
    # Exemples statiques, à remplacer par interactions BD
    return {
        "nb_scrappes": 100,
        "nb_en_file": 10,
        "nb_echecs": 2,
        "pourcentage_valides": 88,
    }

def get_ips():
    return [
        {"ip": "1.2.3.4", "statut": "actif", "nb_requetes": 20},
        {"ip": "5.6.7.8", "statut": "cooldown", "nb_requetes": 4},
    ]

def rescrape_range(start, end):
    # Implémenter logique rescrape ici
    return {"message": f"Rescrape lancé pour {start} à {end}"}

def reactivate_ip(ip):
    # Implémenter
    return {"message": f"IP {ip} réactivée"}
