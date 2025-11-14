from fastapi import FastAPI, HTTPException, BackgroundTasks, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from app.services.csv_loader import charger_csv, rechercher_entreprise_csv
from app.services.scraping_queue import enqueue_scraping_task, scraping_status
from app.services.admin import get_stats, get_ips, rescrape_range, reactivate_ip
import asyncio

app = FastAPI()

# CORS configuration (ajoute '*' en dev si besoin)
origins = [
    "http://localhost:3000",
    "https://expert-barnacle-jwvq979jq96cqwxj-3001.app.github.dev",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MongoDB connection
mongo_client = AsyncIOMotorClient("mongodb://localhost:27017")
mongodb = mongo_client["airflow_kbo"]
entreprise_collection = mongodb["entreprises"]

# Charge le CSV en mémoire (optionnel selon ta log)
charger_csv()

# Recherche entreprise d'abord en CSV, puis MongoDB
async def rechercher_entreprise(numero):
    data = rechercher_entreprise_csv(numero)
    if data:
        return data
    entreprise = await entreprise_collection.find_one({"numero": numero})
    if entreprise:
        return entreprise
    return None

# Endpoint recherche entreprise, lance scraping si absent
@app.get("/entreprise/{numero}")
async def get_entreprise(numero: str, background_tasks: BackgroundTasks):
    data = await rechercher_entreprise(numero)
    if not data:
        enqueue_scraping_task(numero)
        return {"status": "en_cours", "message": "Scraping en cours"}
    return data

# API statut scraping
@app.get("/entreprise/{numero}/status")
async def status_entreprise(numero: str):
    return scraping_status(numero)

# API Admin - stats
@app.get("/admin/stats")
async def admin_stats():
    return get_stats()

# API Admin - IPs
@app.get("/admin/ips")
async def admin_ips():
    return get_ips()

# API Admin - rescrape (intervalle dates)
@app.post("/admin/rescrape")
async def admin_rescrape(start_date: str, end_date: str):
    return rescrape_range(start_date, end_date)

# API Admin - reprise IP
@app.post("/admin/reactivate_ip")
async def admin_reactivate_ip(ip: str):
    return reactivate_ip(ip)

# WebSocket pour push statut temps réel
@app.websocket("/ws/status")
async def websocket_status(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = scraping_status()
            await websocket.send_json(data)
            await asyncio.sleep(5)
    except WebSocketDisconnect:
        pass
