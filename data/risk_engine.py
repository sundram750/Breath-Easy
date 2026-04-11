"""BreathEasy Risk Scoring Engine with Empirical Coefficients"""
from config import RISK_TIERS
from datetime import datetime, timedelta

# Coefficients based on approximated literature hazard ratios for exacerbations
# e.g., PM2.5 has a higher weight than PM10 per unit normalized.
WEIGHTS = {
    "pm25": 0.35,
    "pm10": 0.15,
    "no2":  0.10,
    "o3":   0.15,
    "pollen": 0.10,
    "temp_extreme": 0.10,
    "hum_extreme": 0.05
}

def normalize_val(val: float, max_val: float) -> float:
    return min(float(val) / max_val, 1.0)

def calculate_temp_penalty(temp: float) -> float:
    t = float(temp)
    if t <= 15: return min((15 - t) / 20.0, 1.0)
    if t >= 35: return min((t - 35) / 15.0, 1.0)
    return abs(t - 22) / (35.0 - 22) * 0.3

def calculate_hum_penalty(hum: float) -> float:
    h = float(hum)
    if h >= 70: return min((h - 70) / 30.0, 1.0)
    if h <= 20: return min((20 - h) / 20.0, 1.0)
    return max(0, (abs(h - 50) / 20.0) * 0.3)

def get_tier(score: float, adjustment: float = 0.0) -> dict:
    adj_score = min(score + adjustment, 1.0)
    for (lo, hi, name, emoji, color, label) in RISK_TIERS:
        if lo <= adj_score < hi:
            return {"name": name, "emoji": emoji, "color": color, "label": label, "adj_score": adj_score}
    return {"name": "critical", "emoji": "🚨", "color": "#e53935", "label": "Critical Risk", "adj_score": adj_score}

def get_patient_adjustment(patient_id: int) -> float:
    if not patient_id:
        return 0.0
    try:
        from data.database import get_db, DailyLog
        db = get_db()
        # Look at last 14 days
        cutoff = datetime.utcnow() - timedelta(days=14)
        logs = db.query(DailyLog).filter(DailyLog.patient_id == patient_id, DailyLog.log_date >= cutoff).all()
        
        # If the patient consistently reports high symptoms (>7) we add a penalty
        high_symptoms = [l for l in logs if l.symptom_severity >= 7]
        if len(high_symptoms) >= 3:
            return 0.15  # bumps them up half a tier
        elif len(high_symptoms) >= 1:
            return 0.05
    except Exception as e:
        pass
    return 0.0

def calculate_risk(pm25: float, pm10: float, no2: float, o3: float, pollen: float, temp: float, humidity: float, patient_id: int = None) -> dict:
    n_pm25 = normalize_val(pm25, 120)  # WHO/Indian clinical threshold approximation
    n_pm10 = normalize_val(pm10, 200)
    n_no2  = normalize_val(no2, 100)
    n_o3   = normalize_val(o3, 100)
    n_pol  = normalize_val(pollen, 80)
    n_temp = calculate_temp_penalty(temp)
    n_hum  = calculate_hum_penalty(humidity)

    base_score = (
        WEIGHTS["pm25"] * n_pm25 +
        WEIGHTS["pm10"] * n_pm10 +
        WEIGHTS["no2"]  * n_no2 +
        WEIGHTS["o3"]   * n_o3 +
        WEIGHTS["pollen"] * n_pol +
        WEIGHTS["temp_extreme"] * n_temp +
        WEIGHTS["hum_extreme"] * n_hum
    )
    
    adj = get_patient_adjustment(patient_id)
    tier = get_tier(base_score, adj)
    
    return {
        "score":      round(base_score, 3),
        "score_pct":  round(tier["adj_score"] * 100, 1),
        "base_score_pct": round(base_score * 100, 1),
        "adjustment": round(adj * 100, 1),
        "tier":       tier["name"],
        "tier_label": tier["label"],
        "tier_color": tier["color"],
        "tier_emoji": tier["emoji"],
        "pm25_norm":  n_pm25,
        "pm10_norm":  n_pm10,
        "no2_norm":   n_no2,
        "o3_norm":    n_o3,
        "pol_norm":   n_pol,
        "temp_norm":  n_temp,
        "hum_norm":   n_hum,
    }
