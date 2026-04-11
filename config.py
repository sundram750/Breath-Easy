# BreathEasy Configuration
# Add your API keys here to switch from demo to live data

OPENWEATHER_API_KEY = ""   # https://openweathermap.org/api (free)
AQICN_TOKEN = ""           # https://aqicn.org/data-platform/token/ (free)

USE_LIVE_DATA = bool(OPENWEATHER_API_KEY and AQICN_TOKEN)

# Risk algorithm weights (R_total = 0.5*AQI + 0.3*Temp + 0.2*Humidity)
WEIGHTS = {"aqi": 0.5, "temp": 0.3, "humidity": 0.2}

# Risk tier definitions
RISK_TIERS = [
    (0.00, 0.30, "low",      "🟢", "#00c851", "Low Risk"),
    (0.30, 0.55, "moderate", "🟡", "#ffbb33", "Moderate Risk"),
    (0.55, 0.75, "high",     "🔴", "#ff6b35", "High Risk"),
    (0.75, 1.01, "critical", "🚨", "#e53935", "Critical Risk"),
]

CITIES = ["Delhi", "Mumbai", "Bengaluru", "Chennai", "Hyderabad", "Kolkata", "Pune"]

APP_NAME    = "BreathEasy"
APP_TAGLINE = "Real-Time Asthma Risk Intelligence for India's Smart Cities"
