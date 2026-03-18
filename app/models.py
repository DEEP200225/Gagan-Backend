from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Station(Base):
    __tablename__ = "stations"

    id = Column(Integer, primary_key=True)
    code = Column(String)
    name = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    height = Column(Float)
    ip_address = Column(String)

    receiver_status = relationship("ReceiverStatus", back_populates="station")


class ReceiverStatus(Base):
    __tablename__ = "receiver_status"

    id = Column(Integer, primary_key=True)

    station_id = Column(Integer, ForeignKey("stations.id"))  # ⭐ IMPORTANT FIX

    status = Column(String)
    last_seen = Column(DateTime)

    station = relationship("Station", back_populates="receiver_status")