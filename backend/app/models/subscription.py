from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, func
from app.db.session import Base


class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=False, index=True)
    full_name = Column(String(150), nullable=True)
    phone = Column(String(40), nullable=True)
    email = Column(String(180), nullable=True)
    preferred_language = Column(String(10), default="ar")
    flood_alerts = Column(Boolean, default=True)
    heat_alerts = Column(Boolean, default=True)
    dust_alerts = Column(Boolean, default=True)
    wind_alerts = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
