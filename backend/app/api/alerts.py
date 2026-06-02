from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.alert import Alert
from app.models.location import Location
from app.schemas.alert import AlertCreate, AlertOut
from app.services.google_weather import GoogleWeatherService
from app.services.risk_engine import WeatherPoint, assess_weather, alert_message

router = APIRouter(prefix="/alerts", tags=["alerts"])


@router.get("", response_model=list[AlertOut])
def list_alerts(status: str = "active", db: Session = Depends(get_db)):
    return db.query(Alert).filter(Alert.status == status, Alert.is_public == True).order_by(Alert.created_at.desc()).all()


@router.post("", response_model=AlertOut)
def create_alert(payload: AlertCreate, db: Session = Depends(get_db)):
    location = db.get(Location, payload.location_id)
    if not location:
        raise HTTPException(status_code=404, detail="Location not found")
    alert = Alert(**payload.model_dump())
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return alert


@router.post("/assess/{location_id}", response_model=AlertOut)
async def assess_location(location_id: int, db: Session = Depends(get_db)):
    location = db.get(Location, location_id)
    if not location:
        raise HTTPException(status_code=404, detail="Location not found")

    weather = await GoogleWeatherService().current_conditions(location.latitude, location.longitude)
    assessment = assess_weather(
        WeatherPoint(
            temperature_c=weather.get("temperature_c"),
            precipitation_mm_24h=weather.get("precipitation_mm_24h"),
            precipitation_probability=weather.get("precipitation_probability"),
            wind_kph=weather.get("wind_kph"),
            condition=weather.get("condition"),
        )
    )
    title, message, actions = alert_message(location.name, assessment)
    alert = Alert(
        location_id=location.id,
        hazard_type="multi_hazard",
        risk_level=assessment["overall"],
        title=title,
        message=message,
        source=weather.get("source", "system"),
        recommended_actions=actions,
    )
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return alert
