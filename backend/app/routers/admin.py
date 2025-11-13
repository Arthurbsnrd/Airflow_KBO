from fastapi import APIRouter
from typing import Dict, List

router = APIRouter()

fake_stats = {
    "total_scrapped": 1200,
    "in_queue": 345,
    "failures": 12,
    "valid_percent": 89.0
}

fake_ips = [
    {"ip": "192.168.1.1", "status": "actif", "requests_ok": 1800},
    {"ip": "192.168.1.2", "status": "cooldown", "requests_ok": 400},
]

@router.get("/stats")
async def get_stats() -> Dict:
    return fake_stats

@router.get("/ips")
async def get_ips() -> List[Dict]:
    return fake_ips

@router.post("/rescrape")
async def post_rescrape(start_date: str, end_date: str) -> Dict:
    return {"message": f"Rescraping lancé pour la période {start_date} à {end_date}"}

@router.post("/reprise-ip")
async def post_reprise_ip(ip: str) -> Dict:
    return {"message": f"Réactivation de l’IP {ip} effectuée"}
