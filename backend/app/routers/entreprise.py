from fastapi import APIRouter, HTTPException
from typing import Dict

router = APIRouter()

fake_cache = {}
fake_db = {}

@router.get("/{numero}")
async def get_entreprise(numero: str) -> Dict:
    if numero in fake_cache:
        return {"status": "disponible", "data": fake_cache[numero]}
    if numero in fake_db:
        return {"status": "disponible", "data": fake_db[numero]}
    return {"status": "en_cours", "message": "Scraping task en cours pour cette entreprise"}

@router.get("/{numero}/status")
async def get_status(numero: str) -> Dict:
    status_data = {
        "status": "en_cours",
        "progression": 45  # %
    }
    return status_data
