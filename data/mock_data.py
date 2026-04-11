"""Mock / demo data for BreathEasy — used when API keys are not set."""
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

CITY_DATA = {
    "Delhi":     {"aqi": 182, "pm25": 110, "pm10": 180, "no2": 45, "o3": 60, "pollen": 80, "temp": 33, "humidity": 38, "state": "Delhi NCR"},
    "Mumbai":    {"aqi": 88,  "pm25": 45, "pm10": 90, "no2": 30, "o3": 40, "pollen": 20, "temp": 32, "humidity": 76, "state": "Maharashtra"},
    "Bengaluru": {"aqi": 47,  "pm25": 20, "pm10": 40, "no2": 15, "o3": 25, "pollen": 50, "temp": 27, "humidity": 62, "state": "Karnataka"},
    "Chennai":   {"aqi": 78,  "pm25": 35, "pm10": 70, "no2": 25, "o3": 30, "pollen": 10, "temp": 35, "humidity": 82, "state": "Tamil Nadu"},
    "Hyderabad": {"aqi": 92,  "pm25": 40, "pm10": 85, "no2": 35, "o3": 35, "pollen": 30, "temp": 36, "humidity": 43, "state": "Telangana"},
    "Kolkata":   {"aqi": 158, "pm25": 90, "pm10": 150, "no2": 55, "o3": 50, "pollen": 40, "temp": 34, "humidity": 73, "state": "West Bengal"},
    "Pune":      {"aqi": 63,  "pm25": 25, "pm10": 55, "no2": 20, "o3": 30, "pollen": 60, "temp": 30, "humidity": 52, "state": "Maharashtra"},
}

# AQI quality labels
AQI_LABELS = [
    (0,   50,  "Good",            "#00e400"),
    (51,  100, "Satisfactory",    "#92d050"),
    (101, 200, "Moderate",        "#ffff00"),
    (201, 300, "Poor",            "#ff7e00"),
    (301, 400, "Very Poor",       "#ff0000"),
    (401, 500, "Severe",          "#7e0023"),
]


def aqi_label(aqi: int) -> tuple:
    for lo, hi, label, color in AQI_LABELS:
        if lo <= aqi <= hi:
            return label, color
    return "Severe", "#7e0023"


def get_historical(city: str = "Delhi", days: int = 180) -> pd.DataFrame:
    """Generate realistic historical data with seasonal patterns."""
    rng  = np.random.default_rng(seed=42)
    end  = datetime(2026, 3, 25)
    dates = [end - timedelta(days=x) for x in range(days - 1, -1, -1)]

    base  = CITY_DATA.get(city, CITY_DATA["Delhi"])
    aqis, pm25s, pm10s, no2s, o3s, pols, temps, hums = [], [], [], [], [], [], [], []

    for d in dates:
        m = d.month
        if m in (10, 11):   sf = 3.0   # burn season spike
        elif m in (12, 1):  sf = 2.2   # winter inversion
        elif m in (2, 3):   sf = 1.4
        elif m in (4, 5):   sf = 1.6
        else:               sf = 0.75  # monsoon washout

        aqi = float(base["aqi"]) / 1.4 * sf + rng.normal(0, 18)
        aqis.append(int(np.clip(aqi, 20, 500)))

        pm25s.append(int(np.clip(float(base["pm25"]) / 1.4 * sf + rng.normal(0, 10), 0, 400)))
        pm10s.append(int(np.clip(float(base["pm10"]) / 1.4 * sf + rng.normal(0, 15), 0, 500)))
        no2s.append(int(np.clip(float(base["no2"]) / 1.4 * sf + rng.normal(0, 5), 0, 200)))
        o3s.append(int(np.clip(float(base["o3"]) / 1.4 * sf + rng.normal(0, 5), 0, 200)))
        pols.append(int(np.clip(float(base["pollen"]) / 1.4 * sf + rng.normal(0, 5), 0, 100)))

        temps.append(round(float(base["temp"]) + rng.normal(0, 2.5), 1))
        hums.append(round(float(np.clip(base["humidity"] + rng.normal(0, 8), 10, 100)), 1))

    return pd.DataFrame({
        "date": dates, "aqi": aqis, "pm25": pm25s, "pm10": pm10s,
        "no2": no2s, "o3": o3s, "pollen": pols,
        "temp": temps, "humidity": hums
    })


def get_forecast(city: str = "Delhi", days: int = 7) -> list[dict]:
    from data.risk_engine import calculate_risk
    rng   = np.random.default_rng(seed=77)
    start = datetime(2026, 3, 25)
    c     = CITY_DATA.get(city, CITY_DATA["Delhi"])
    out   = []
    for i in range(days):
        aqi  = int(np.clip(c["aqi"] + rng.normal(0, 22), 20, 500))
        pm25 = int(np.clip(c["pm25"] + rng.normal(0, 10), 0, 400))
        pm10 = int(np.clip(c["pm10"] + rng.normal(0, 15), 0, 500))
        no2  = int(np.clip(c["no2"] + rng.normal(0, 5), 0, 200))
        o3   = int(np.clip(c["o3"] + rng.normal(0, 5), 0, 200))
        pol  = int(np.clip(c["pollen"] + rng.normal(0, 5), 0, 100))
        
        temp = round(float(c["temp"]) + rng.normal(0, 2), 1)
        hum  = round(float(np.clip(c["humidity"] + rng.normal(0, 6), 10, 100)), 1)
        r    = calculate_risk(pm25, pm10, no2, o3, pol, temp, hum)
        out.append({
            "day":        (start + timedelta(days=i)).strftime("%a %d %b"),
            "aqi": aqi, "pm25": pm25, "pm10": pm10, "no2": no2, "o3": o3, "pollen": pol,
            "temp": temp, "humidity": hum,
            "risk_score": r["score_pct"],
            "tier_color": r["tier_color"],
            "tier_label": r["tier_label"],
        })
    return out
