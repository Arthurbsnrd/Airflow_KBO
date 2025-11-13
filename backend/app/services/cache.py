import csv

CACHE_FILE = "data/entreprises_cache.csv"

def read_cache(numero):
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get("numero") == numero:
                    return row
    except FileNotFoundError:
        pass
    return None

def update_cache(data):
    pass
