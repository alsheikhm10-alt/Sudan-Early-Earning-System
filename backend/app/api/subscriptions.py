from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.location import Location
from app.models.subscription import Subscription
from app.schemas.subscription import SubscriptionCreate, SubscriptionOut

router = APIRouter(prefix="/subscriptions", tags=["subscriptions"])


@router.post("", response_model=SubscriptionOut)
def subscribe(payload: SubscriptionCreate, db: Session = Depends(get_db)):
    if not db.get(Location, payload.location_id):
        raise HTTPException(status_code=404, detail="Location not found")
    subscription = Subscription(**payload.model_dump())
    db.add(subscription)
    db.commit()
    db.refresh(subscription)
    return subscription
