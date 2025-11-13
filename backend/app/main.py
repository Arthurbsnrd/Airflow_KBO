from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import entreprise, admin


app = FastAPI(title="KBO Airflow Backend API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(entreprise.router, prefix="/entreprise", tags=["Entreprise"])
app.include_router(admin.router, prefix="/admin", tags=["Admin"])
