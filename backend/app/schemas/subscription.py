from pydantic import BaseModel, EmailStr


class SubscriptionCreate(BaseModel):
    location_id: int
    full_name: str | None = None
    phone: str | None = None
    email: EmailStr | None = None
    preferred_language: str = "ar"
    flood_alerts: bool = True
    heat_alerts: bool = True
    dust_alerts: bool = True
    wind_alerts: bool = True


class SubscriptionOut(SubscriptionCreate):
    id: int

    class Config:
        from_attributes = True
