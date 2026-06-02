from datetime import datetime
from pydantic import BaseModel


class AlertCreate(BaseModel):
    location_id: int
    hazard_type: str
    risk_level: str
    title: str
    message: str
    source: str = "admin"
    recommended_actions: list[str] | None = None
    starts_at: datetime | None = None
    ends_at: datetime | None = None


class AlertOut(AlertCreate):
    id: int
    status: str
    is_public: bool
    created_at: datetime

    class Config:
        from_attributes = True
