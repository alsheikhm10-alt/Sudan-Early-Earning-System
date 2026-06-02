from app.db.session import SessionLocal, Base, engine
from app.models.location import Location

Base.metadata.create_all(bind=engine)

data = [
    {"state": "Khartoum", "locality": "Khartoum", "name": "Khartoum", "latitude": 15.5007, "longitude": 32.5599},
    {"state": "Red Sea", "locality": "Port Sudan", "name": "Port Sudan", "latitude": 19.6158, "longitude": 37.2164},
    {"state": "Gedaref", "locality": "Gedaref", "name": "Gedaref", "latitude": 14.0349, "longitude": 35.3834},
    {"state": "River Nile", "locality": "Atbara", "name": "Atbara", "latitude": 17.7022, "longitude": 33.9860},
    {"state": "North Darfur", "locality": "El Fasher", "name": "El Fasher", "latitude": 13.6279, "longitude": 25.3494},
    {"state": "Kassala", "locality": "Kassala", "name": "Kassala", "latitude": 15.4510, "longitude": 36.4000},
]

with SessionLocal() as db:
    for item in data:
        exists = db.query(Location).filter(Location.name == item["name"]).first()
        if not exists:
            db.add(Location(country="Sudan", **item))
    db.commit()
    print("Seeded locations")
