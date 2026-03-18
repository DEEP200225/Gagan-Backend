from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class StationResponse(BaseModel):
    id: int
    code: str
    name: str
    latitude: float
    longitude: float
    height: float
    ip_address: str

    class Config:
        from_attributes = True


class ReceiverStatusResponse(BaseModel):
    station_id: int
    status: str
    last_seen: Optional[datetime]


    class Config:
        from_attributes = True


class HeartbeatRequest(BaseModel):
    station_id: int
