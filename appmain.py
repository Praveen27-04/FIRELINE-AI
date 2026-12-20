
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.database import initialize_database, check_database
from app.sensors import generate_sensor_readings

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    print("FireGuard AI database initialized.")
    yield


app = FastAPI(
    title="FireGuard AI",
    description="3D Wildfire Monitoring and Containment Platform",
    version="1.0.0",
    lifespan=lifespan
)

app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static"
)


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/api/health")
def health_check():
    try:
        database_status = check_database()

        return {
            "success": True,
            "application": "FireGuard AI",
            "backend": "online",
            "database": "connected" if database_status else "offline"
        }

    except Exception as error:
        return {
            "success": False,
            "application": "FireGuard AI",
            "backend": "online",
            "database": "error",
            "message": str(error)
        }


@app.get("/api/project-info")
def project_info():
    return {
        "name": "FireGuard AI",
        "description": "Intelligent Wildfire Monitoring and Containment System",
        "grid_size": "64 x 64",
        "total_cells": 4096,
        "cell_area": "100m x 100m",
        "simulation_interval": "10 minutes",
        "sensors": [
            "Temperature",
            "Smoke",
            "Humidity",
            "Wind"
        ],
        "simulation_status": "Not started"
    }


@app.get("/api/sensors/latest")
def latest_sensor_readings():
    return {
        "success": True,
        "readings": generate_sensor_readings()
    }
@app.get("/api/sensors/latest")
def latest_sensor_readings():
    return {
        "success": True,
        "readings": generate_sensor_readings()
    }