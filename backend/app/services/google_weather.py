import httpx
from app.core.config import settings


class GoogleWeatherService:
    def __init__(self):
        self.api_key = settings.google_weather_api_key
        self.base_url = settings.google_weather_base_url.rstrip("/")

    async def current_conditions(self, latitude: float, longitude: float) -> dict:
        if not self.api_key:
            # Safe local demo data so the app runs without paid API credentials.
            return {
                "temperature_c": 42.5,
                "precipitation_mm_24h": 18,
                "precipitation_probability": 45,
                "wind_kph": 28,
                "condition": "clear",
                "source": "demo",
            }

        url = f"{self.base_url}/currentConditions:lookup"
        params = {
            "key": self.api_key,
            "location.latitude": latitude,
            "location.longitude": longitude,
        }
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            payload = response.json()

        # Google payload field names can vary by endpoint/version; keep raw payload too.
        return {
            "temperature_c": payload.get("temperature", {}).get("degrees"),
            "precipitation_mm_24h": payload.get("precipitation", {}).get("qpf", {}).get("quantity"),
            "precipitation_probability": payload.get("precipitation", {}).get("probability", {}).get("percent"),
            "wind_kph": payload.get("wind", {}).get("speed", {}).get("value"),
            "condition": payload.get("weatherCondition", {}).get("description", {}).get("text"),
            "source": "google_weather",
            "raw": payload,
        }
