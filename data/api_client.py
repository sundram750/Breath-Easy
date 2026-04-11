"""BreathEasy API Client — wraps OpenWeatherMap + AQICN with mock fallback."""
import requests
from config import OPENWEATHER_API_KEY, AQICN_TOKEN, USE_LIVE_DATA
from data.mock_data import CITY_DATA


CITY_COORDS = {
    "Delhi":     (28.6139, 77.2090),
    "Mumbai":    (19.0760, 72.8777),
    "Bengaluru": (12.9716, 77.5946),
    "Chennai":   (13.0827, 80.2707),
    "Hyderabad": (17.3850, 78.4867),
    "Kolkata":   (22.5726, 88.3639),
    "Pune":      (18.5204, 73.8567),
}


def _fetch_weather_live(city: str) -> dict:
    lat, lon = CITY_COORDS[city]
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
    )
    r = requests.get(url, timeout=8)
    r.raise_for_status()
    d = r.json()
    return {
        "temp":     round(d["main"]["temp"], 1),
        "humidity": d["main"]["humidity"],
        "desc":     d["weather"][0]["description"].title(),
    }


def _fetch_aqi_live(city: str) -> dict:
    lat, lon = CITY_COORDS[city]
    url = f"https://api.waqi.info/feed/geo:{lat};{lon}/?token={AQICN_TOKEN}"
    r = requests.get(url, timeout=8)
    r.raise_for_status()
    d = r.json()
    iaqi = d.get("data", {}).get("iaqi", {})
    return {
        "aqi": int(d["data"]["aqi"]),
        "pm25": float(iaqi.get("pm25", {}).get("v", 0)),
        "pm10": float(iaqi.get("pm10", {}).get("v", 0)),
        "no2": float(iaqi.get("no2", {}).get("v", 0)),
        "o3": float(iaqi.get("o3", {}).get("v", 0)),
    }


def get_city_conditions(city: str) -> dict:
    """Return current pollutants, temp, humidity for a city. Falls back to mock data."""
    mock = CITY_DATA.get(city, CITY_DATA["Delhi"])
    if not USE_LIVE_DATA:
        return {
            "aqi":      mock.get("aqi", 0),
            "pm25":     mock.get("pm25", 0),
            "pm10":     mock.get("pm10", 0),
            "no2":      mock.get("no2", 0),
            "o3":       mock.get("o3", 0),
            "pollen":   mock.get("pollen", 0),
            "temp":     mock.get("temp", 0),
            "humidity": mock.get("humidity", 0),
            "source":   "demo",
        }
    try:
        weather = _fetch_weather_live(city)
        aqi_d   = _fetch_aqi_live(city)
        return {
            "aqi":      aqi_d["aqi"],
            "pm25":     aqi_d["pm25"],
            "pm10":     aqi_d["pm10"],
            "no2":      aqi_d["no2"],
            "o3":       aqi_d["o3"],
            "pollen":   mock.get("pollen", 10), # specific aeroallergen API placeholder
            "temp":     weather["temp"],
            "humidity": weather["humidity"],
            "desc":     weather.get("desc", ""),
            "source":   "live",
        }
    except Exception:
        return {
            "aqi":      mock.get("aqi", 0),
            "pm25":     mock.get("pm25", 0),
            "pm10":     mock.get("pm10", 0),
            "no2":      mock.get("no2", 0),
            "o3":       mock.get("o3", 0),
            "pollen":   mock.get("pollen", 0),
            "temp":     mock.get("temp", 0),
            "humidity": mock.get("humidity", 0),
            "source":   "demo (API error)",
        }
