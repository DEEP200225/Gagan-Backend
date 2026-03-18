import os
import asyncio
from fastapi.responses import FileResponse
from fastapi import HTTPException

from typing import List
from datetime import datetime, timedelta

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.database import SessionLocal, engine
from app.models import Station, ReceiverStatus
from app.schemas import (
    StationResponse,
    ReceiverStatusResponse,
    HeartbeatRequest
)
from app import models

app = FastAPI(title="GAGAN TEC Backend")

# ---------------- TEC IMAGE BASE FOLDER ----------------
base_dir = os.path.dirname(os.path.abspath(__file__))   # .../app
project_root = os.path.dirname(base_dir)                # .../Gagan_Backend
TEC_FOLDER = os.path.join(project_root, "tec_images")

# ---------------- MONITORING SETTINGS ----------------
DOWN_THRESHOLD_MINUTES = 5
CHECK_INTERVAL_SECONDS = 30


# ---------------- CORS (frontend ports) ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:5175",
        "http://localhost:5176",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
        "http://127.0.0.1:5175",
        "http://127.0.0.1:5176",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------- Dependency ----------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------- Background Task: Auto DOWN checker ----------------
async def receiver_status_checker():
    """
    Runs forever.
    Every CHECK_INTERVAL_SECONDS:
      - marks receiver DOWN if last_seen older than DOWN_THRESHOLD_MINUTES
    """
    while True:
        try:
            db = SessionLocal()
            now = datetime.utcnow()
            threshold = now - timedelta(minutes=DOWN_THRESHOLD_MINUTES)

            all_status = db.query(ReceiverStatus).all()

            changed = 0
            for rs in all_status:
                # If last_seen is too old -> DOWN
                if rs.last_seen and rs.last_seen < threshold:
                    if rs.status != "DOWN":
                        rs.status = "DOWN"
                        changed += 1

            if changed > 0:
                db.commit()

            db.close()

        except Exception as e:
            print("ERROR in receiver_status_checker:", e)

        await asyncio.sleep(CHECK_INTERVAL_SECONDS)


# ---------------- Startup ----------------
@app.on_event("startup")
async def startup_event():
    models.Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    # Insert stations once (handled by add_stations.py)
    if db.query(Station).count() == 0:
        print("No stations found. Run add_stations.py to populate the database.")

    # Initialize receiver status for each station
    for station in db.query(Station).all():
        if not db.query(ReceiverStatus).filter(
            ReceiverStatus.station_id == station.id
        ).first():
            db.add(
                ReceiverStatus(
                    station_id=station.id,
                    status="UP",
                    last_seen=datetime.utcnow()
                )
            )

    db.commit()
    db.close()

    # Start background checker
    asyncio.create_task(receiver_status_checker())


# ---------------- Root ----------------
@app.get("/")
def root():
    return {"message": "GAGAN backend is running"}


# ---------------- Stations ----------------
@app.get("/stations", response_model=List[StationResponse])
def get_stations(db: Session = Depends(get_db)):
    return db.query(Station).all()


# ---------------- Receiver Status ----------------
@app.get("/receiver-status", response_model=List[ReceiverStatusResponse])
def get_receiver_status(db: Session = Depends(get_db)):
    return db.query(ReceiverStatus).all()


# ---------------- Heartbeat ----------------
@app.post("/heartbeat")
def receive_heartbeat(
    heartbeat: HeartbeatRequest,
    db: Session = Depends(get_db)
):
    rs = db.query(ReceiverStatus).filter(
        ReceiverStatus.station_id == heartbeat.station_id
    ).first()

    if not rs:
        return {"error": "Station not found"}

    rs.last_seen = datetime.utcnow()
    rs.status = "UP"

    db.commit()

    return {
        "message": "Heartbeat received",
        "station_id": heartbeat.station_id,
        "last_seen": rs.last_seen
    }


# ---------------- Simulate Down (still useful for testing) ----------------
@app.post("/simulate-down/{station_id}")
def simulate_receiver_down(
    station_id: int,
    db: Session = Depends(get_db)
):
    rs = db.query(ReceiverStatus).filter(
        ReceiverStatus.station_id == station_id
    ).first()

    if not rs:
        return {"error": "Station not found"}

    # Simulate DOWN by setting last_seen old
    rs.last_seen = datetime.utcnow() - timedelta(minutes=10)
    rs.status = "DOWN"

    db.commit()

    return {
        "message": "Receiver simulated as DOWN",
        "station_id": station_id,
        "last_seen": rs.last_seen
    }


# ---------------- TEC: Check if image exists ----------------
@app.get("/tec/exists/{station_name}/{date}")
def tec_image_exists(station_name: str, date: str):
    """
    Checks if TEC graph exists.
    Example:
    /tec/exists/Delhi/2004-01-01
    """

    jpg_path = os.path.join(TEC_FOLDER, station_name, f"{date}.jpg")
    png_path = os.path.join(TEC_FOLDER, station_name, f"{date}.png")

    return {
        "station": station_name,
        "date": date,
        "exists": os.path.exists(jpg_path) or os.path.exists(png_path)
    }


# ---------------- TEC GRAPH IMAGE ----------------
@app.get("/tec/graph/{station_name}/{date}")
def get_tec_graph(station_name: str, date: str):
    """
    Example:
    /tec/graph/Delhi/2004-01-01
    Will return:
    tec_images/Delhi/2004-01-01.jpg
    """

    jpg_path = os.path.join(TEC_FOLDER, station_name, f"{date}.jpg")
    png_path = os.path.join(TEC_FOLDER, station_name, f"{date}.png")

    if os.path.exists(jpg_path):
        return FileResponse(jpg_path, media_type="image/jpeg")

    if os.path.exists(png_path):
        return FileResponse(png_path, media_type="image/png")

    raise HTTPException(status_code=404, detail="TEC graph not found")
