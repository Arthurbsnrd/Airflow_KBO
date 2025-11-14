import csv
import os

CACHE_FILE = "data/entreprises_cache.csv"

def read_cache(numero):
    if not os.path.exists(CACHE_FILE):
        return None
    with open(CACHE_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("numero") == numero:
                return row
    return None

def update_cache(data):
    fieldnames = data.keys()
    rows = []
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
    rows = [row for row in rows if row.get("numero") != data.get("numero")]
    rows.append(data)
    with open(CACHE_FILE, "w", encoding="utf-8", newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
