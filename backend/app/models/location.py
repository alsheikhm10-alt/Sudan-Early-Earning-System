from sqlalchemy import Column, Integer, String, Float, DateTime, func
from app.db.session import Base


class Location(Base):
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)
    country = Column(String(100), default="Sudan", nullable=False)
    state = Column(String(120), nullable=False, index=True)
    locality = Column(String(120), nullable=True, index=True)
    name = Column(String(150), nullable=False, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
