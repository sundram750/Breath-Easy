"""BreathEasy Personalized Suggestions Engine."""

# ---------------------------------------------------------------------------
# Suggestion templates keyed by (tier, age_group, severity)
# ---------------------------------------------------------------------------

_LOW = {
    "headline":    "🟢 All Clear — Great Day Today!",
    "summary":     "Air quality and weather are favorable. Enjoy the day while staying mindful.",
    "outdoor":     "✅ Outdoor activities are safe. Go for it!",
    "medication":  "Maintain your regular medication schedule as prescribed.",
    "precautions": [
        "Carry your reliever inhaler as standard practice.",
        "Monitor AQI if planning extended outdoor exercise.",
        "Stay hydrated throughout the day.",
    ],
    "emergency": False,
}

_MODERATE_BASE = {
    "child_mild": {
        "headline":   "🟡 Moderate Risk — Light Caution for Children",
        "summary":    "Air quality is acceptable but precautions are advised for young asthma patients.",
        "outdoor":    "ℹ️ Outdoor play okay — keep sessions under 30 minutes.",
        "medication": "Ensure reliever inhaler is in the school bag today.",
        "precautions": [
            "Skip high-intensity PE / sports during peak hours (8–11 AM).",
            "Alert teacher/school nurse of your child's condition today.",
            "Drink plenty of water.",
        ],
        "emergency": False,
    },
    "child_moderate": {
        "headline":   "🟡 Moderate Risk — Take Precautions",
        "summary":    "Conditions require active caution for children with moderate asthma.",
        "outdoor":    "⚠️ Limit outdoor time to 15–20 minutes maximum.",
        "medication": "Administer controller medication as scheduled. Keep reliever handy.",
        "precautions": [
            "Watch for early symptoms: coughing, wheezing, chest tightness.",
            "Keep classroom windows closed in afternoon.",
            "Inform school nurse — share today's risk level.",
        ],
        "emergency": False,
    },
    "child_severe": {
        "headline":   "🟡 Moderate Risk — Significant Vigilance Needed",
        "summary":    "Moderate conditions pose real risk for children with severe asthma.",
        "outdoor":    "🚫 No outdoor activities today.",
        "medication": "Controller + reliever inhalers must both be at school. Take controller now.",
        "precautions": [
            "Provide school with written emergency action plan.",
            "Parent/guardian should be reachable throughout the day.",
            "Watch closely for any breathing difficulty.",
        ],
        "emergency": False,
    },
    "adult_mild": {
        "headline":   "🟡 Moderate Risk — Stay Alert",
        "summary":    "Air quality is fair. Brief outdoor activities are generally manageable.",
        "outdoor":    "ℹ️ Keep outdoor activities under 45 minutes.",
        "medication": "Carry reliever inhaler. Continue controller medications as scheduled.",
        "precautions": [
            "Avoid exercising near busy roads or construction sites.",
            "Monitor for symptoms if spending time outdoors.",
            "Check AQI again in the evening.",
        ],
        "emergency": False,
    },
    "adult_moderate": {
        "headline":   "🟡 Moderate Risk — Active Precautions Required",
        "summary":    "Today's AQI and weather combination requires careful management.",
        "outdoor":    "⚠️ Limit outdoor time. Avoid high-exertion activities.",
        "medication": "Take controller inhaler as scheduled. Reliever must be within reach.",
        "precautions": [
            "Use an N95 mask if going outdoors.",
            "Avoid rush-hour commuting if possible.",
            "Check your peak flow meter if you use one.",
        ],
        "emergency": False,
    },
    "adult_severe": {
        "headline":   "🟡 Moderate Risk — High-Severity Patient Alert",
        "summary":    "With severe asthma, moderate AQI demands careful management.",
        "outdoor":    "🚫 Avoid unnecessary outdoor exposure today.",
        "medication": "Take controller inhaler. Reliever must be on your person at all times.",
        "precautions": [
            "Work from home if possible.",
            "Use air purifier indoors.",
            "Contact your pulmonologist if symptoms emerge.",
            "Activate Part 2 of your Asthma Action Plan.",
        ],
        "emergency": False,
    },
    "senior_mild": {
        "headline":   "🟡 Moderate Risk — Seniors Take Note",
        "summary":    "Conditions are manageable with precautions for senior patients.",
        "outdoor":    "ℹ️ Morning walk is okay; avoid midday / afternoon outdoors.",
        "medication": "Take all medications as prescribed. Do not skip any doses.",
        "precautions": [
            "Stay away from dusty or smoky environments.",
            "Rest immediately if you feel any chest discomfort.",
            "Inform a family member about today's air quality.",
        ],
        "emergency": False,
    },
    "senior_moderate": {
        "headline":   "🟡 Moderate Risk — Senior Alert",
        "summary":    "Moderate conditions pose significant risk for seniors with asthma.",
        "outdoor":    "⚠️ Minimize outdoor exposure. Prefer AC / ventilated indoor spaces.",
        "medication": "Controller + reliever inhalers must both be accessible at all times.",
        "precautions": [
            "Stay cool and well-ventilated indoors.",
            "Have emergency contact numbers saved and ready.",
            "Monitor peak flow readings if available.",
            "Call your doctor if any symptom appears.",
        ],
        "emergency": False,
    },
    "senior_severe": {
        "headline":   "🟡 Moderate Risk — Senior High-Severity Warning",
        "summary":    "Severe asthma in seniors requires maximum caution even at moderate risk.",
        "outdoor":    "🚫 Do not go outdoors today.",
        "medication": "Take all prescribed medications. Have reliever in hand throughout the day.",
        "precautions": [
            "Arrange for a caregiver or family member to be present.",
            "Emergency number (102 / 112) on speed dial.",
            "Monitor breathing every 2 hours.",
            "Seek medical attention immediately if symptoms worsen.",
        ],
        "emergency": False,
    },
}

_HIGH_CHILD = {
    "headline":   "🔴 HIGH RISK — Keep Child Indoors",
    "summary":    "Hazardous conditions for asthmatic children. No outdoor activity allowed.",
    "outdoor":    "🚫 No outdoor activity whatsoever today.",
    "medication": "Ensure controller medication taken this morning. Reliever at school AND home.",
    "precautions": [
        "Inform teacher and school nurse — High Risk Day.",
        "Keep windows and doors closed.",
        "Use air purifier or run AC in recirculation mode.",
        "Watch for warning signs: blue lips, severe wheeze, inability to speak.",
        "Alert parent/guardian if any symptom appears.",
    ],
    "emergency": False,
}

_HIGH_SENIOR = {
    "headline":   "🔴 HIGH RISK — Senior Emergency Protocol",
    "summary":    "Hazardous conditions. Seniors with asthma must stay strictly indoors.",
    "outdoor":    "🚫 Absolutely NO outdoor exposure.",
    "medication": "Take all prescribed medications immediately. Reliever in hand.",
    "precautions": [
        "Call a family member or caregiver to be present.",
        "Emergency number (102 / 112) on speed dial.",
        "Monitor breathing every hour.",
        "Seek emergency care immediately if symptoms worsen.",
    ],
    "emergency": True,
}

_HIGH_ADULT = {
    "headline":   "🔴 HIGH RISK — Activate Your Action Plan",
    "summary":    "Today's air quality is hazardous. Stay indoors and follow your asthma action plan.",
    "outdoor":    "🚫 Avoid all outdoor activity.",
    "medication": "Use controller inhaler. Reliever within arm's reach at all times.",
    "precautions": [
        "Work from home if at all possible. Avoid commuting.",
        "N95 mask mandatory if outdoor exposure is unavoidable.",
        "Seal gaps in windows/doors.",
        "Contact your pulmonologist proactively today.",
    ],
    "emergency": False,
}

_CRITICAL = {
    "headline":   "🚨 CRITICAL RISK — Emergency Action Required NOW",
    "summary":    "Extremely dangerous air quality. This is a medical emergency situation for asthma patients.",
    "outdoor":    "🚫 DO NOT GO OUTDOORS UNDER ANY CIRCUMSTANCES.",
    "medication": "Take controller inhaler IMMEDIATELY. Reliever must be in hand right now.",
    "precautions": [
        "🚨 Call your pulmonologist or emergency line NOW.",
        "Seal all windows and doors completely.",
        "Use air purifier on maximum setting.",
        "Have someone stay with you at all times.",
        "Emergency: Call 102 (Ambulance) or 112 if breathing difficulty occurs.",
        "Activate FULL Emergency Asthma Action Plan.",
    ],
    "emergency": True,
}


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def get_suggestions(
    risk_tier:  str = "low",
    age_group:  str = "adult",
    severity:   str = "moderate",
    medication: str = "reliever_only",
) -> dict:
    """
    Return a suggestion dict for the given patient profile.

    Parameters
    ----------
    risk_tier  : 'low' | 'moderate' | 'high' | 'critical'
    age_group  : 'child' | 'teen' | 'adult' | 'senior'
    severity   : 'mild' | 'moderate' | 'severe'
    medication : 'none' | 'reliever_only' | 'controller_reliever'
    """
    # teen → treated like child for risk purposes
    ag = "child" if age_group == "teen" else age_group

    if risk_tier == "critical":
        sug = dict(_CRITICAL)
        if medication == "none":
            sug["medication"] = (
                "⚠️ You have NO prescribed medication — go to the nearest hospital IMMEDIATELY."
            )
        return sug

    if risk_tier == "low":
        sug = dict(_LOW)
        if medication == "none":
            sug["medication"] = (
                "Consider consulting a doctor if you feel any breathing discomfort."
            )
        return sug

    if risk_tier == "high":
        base = {"child": _HIGH_CHILD, "senior": _HIGH_SENIOR}.get(ag, _HIGH_ADULT)
        sug  = dict(base)
        sug["precautions"] = list(sug["precautions"])
        if medication == "none":
            sug["medication"] = (
                "⚠️ No prescription medication — visit a doctor TODAY. "
                "Unmanaged asthma in high-risk conditions is dangerous."
            )
            sug["precautions"].insert(0, "🚨 Seek immediate medical consultation.")
        elif medication == "controller_reliever":
            sug["medication"] += " Increase controller use only if advised by your doctor."
        return sug

    # moderate
    key = f"{ag}_{severity}"
    if key not in _MODERATE_BASE:
        # fallback: use adult + closest severity
        sev_try = severity if severity in ("mild", "moderate", "severe") else "moderate"
        key = f"adult_{sev_try}"
    sug = dict(_MODERATE_BASE.get(key, _MODERATE_BASE["adult_moderate"]))
    sug["precautions"] = list(sug["precautions"])
    if medication == "none":
        sug["medication"] = (
            "⚠️ No prescribed medication — monitor symptoms carefully. "
            "Consult a doctor if any discomfort arises."
        )
    elif medication == "controller_reliever":
        sug["medication"] += " With controller + reliever, you are well-protected — maintain compliance."
    return sug
