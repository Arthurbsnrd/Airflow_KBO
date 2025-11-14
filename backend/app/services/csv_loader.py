import csv

DATA_CSV_PATH = "./data/entreprise.csv"
enterprise_cache = {}

def charger_csv():
    with open(DATA_CSV_PATH, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=',')
        for row in reader:
            # Index sur le numéro clé du CSV
            numero = row.get('EnterpriseNumber') or row.get('numero')
            if numero:
                enterprise_cache[numero] = row

def rechercher_entreprise_csv(numero):
    return enterprise_cache.get(numero)
