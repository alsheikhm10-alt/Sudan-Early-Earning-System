from pydantic import BaseModel


class LocationBase(BaseModel):
    country: str = "Sudan"
    state: str
    locality: str | None = None
    name: str
    latitude: float
    longitude: float


class LocationCreate(LocationBase):
    pass


class LocationOut(LocationBase):
    id: int

    class Config:
        from_attributes = True
