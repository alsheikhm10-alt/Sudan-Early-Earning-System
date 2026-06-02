from dataclasses import dataclass


@dataclass
class WeatherPoint:
    temperature_c: float | None = None
    precipitation_mm_24h: float | None = None
    precipitation_probability: float | None = None
    wind_kph: float | None = None
    condition: str | None = None


RISK_ORDER = {"green": 0, "yellow": 1, "orange": 2, "red": 3}


def max_risk(*levels: str) -> str:
    return max(levels, key=lambda x: RISK_ORDER.get(x, 0))


def rainfall_risk(mm_24h: float | None) -> str:
    if mm_24h is None:
        return "green"
    if mm_24h >= 80:
        return "red"
    if mm_24h >= 50:
        return "orange"
    if mm_24h >= 25:
        return "yellow"
    return "green"


def heat_risk(temp_c: float | None) -> str:
    if temp_c is None:
        return "green"
    if temp_c >= 46:
        return "red"
    if temp_c >= 43:
        return "orange"
    if temp_c >= 40:
        return "yellow"
    return "green"


def wind_risk(wind_kph: float | None) -> str:
    if wind_kph is None:
        return "green"
    if wind_kph >= 75:
        return "red"
    if wind_kph >= 55:
        return "orange"
    if wind_kph >= 35:
        return "yellow"
    return "green"


def dust_risk(condition: str | None, wind_kph: float | None) -> str:
    text = (condition or "").lower()
    if any(word in text for word in ["dust", "sand", "haze"]):
        return "orange" if (wind_kph or 0) >= 35 else "yellow"
    return "green"


def assess_weather(point: WeatherPoint) -> dict:
    risks = {
        "flood": rainfall_risk(point.precipitation_mm_24h),
        "heat": heat_risk(point.temperature_c),
        "wind": wind_risk(point.wind_kph),
        "dust": dust_risk(point.condition, point.wind_kph),
    }
    overall = max_risk(*risks.values())
    return {"overall": overall, "hazards": risks}


def alert_message(location_name: str, assessment: dict) -> tuple[str, str, list[str]]:
    level = assessment["overall"]
    title = f"{level.upper()} weather risk for {location_name}"
    actions = [
        "Monitor updates regularly.",
        "Avoid flood channels and low-lying roads during heavy rain.",
        "Keep drinking water available during extreme heat.",
        "Secure loose objects during strong winds.",
    ]
    message = (
        f"A {level} risk level has been detected for {location_name}. "
        "Please follow local safety guidance and monitor official updates."
    )
    return title, message, actions
