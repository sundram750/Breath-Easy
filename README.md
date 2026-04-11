# BreathEasy — Real-Time Asthma Risk

**BreathEasy** is a state-of-the-art, real-time clinical-grade asthma risk prediction dashboard designed for smart cities in India (Delhi, Mumbai, Bengaluru, Chennai, Hyderabad, Kolkata, Pune). By integrating environmental data (AQI, PM2.5, NO2, O3, Pollen, Temperature, Humidity) with patient-reported outcomes, the platform evaluates multifaceted risk factors to detect and prevent asthma exacerbations before they occur.

Instead of opaque black-box machine learning models, BreathEasy utilizes a transparent, rule-based clinical risk scoring engine combined with empirically-backed multivariate algorithms, ensuring clinical reliability and ease of interpretability for healthcare providers and patients alike.

## Features

*   **Multi-Variate Risk Engine**: Calculates a robust, scientifically-defensible risk score utilizing live granular airborne pollutant tracking.
*   **Stateful Patient Tracking**: Tracks patient-reported outcomes in a robust database system to correlate environmental triggers with acute symptoms.
*   **City & Trend Views**: Analyzes local, live conditions and trends over time using interactive data charts (via Plotly & Dash).
*   **Personalized Analytics**: Offers patient-specific dashboards (`/patient`) with actionable mitigation suggestions based on environmental severity and symptom history.
*   **Automated Validation**: Provides an automated validation suite (`scripts/validate_model.py`) to systematically demonstrate model sensitivity to exacerbation events.
*   **Live Mode vs. Demo Mode**: Run either off curated mock data (Demo Mode) or integrate directly with live APIs like OpenWeather and AQICN to drive predictions in real time.

---

## 🛠 Technology Stack

*   **Framework**: [Dash](https://dash.plotly.com/) & [Plotly](https://plotly.com/python/) (Python-based Web UI)
*   **Theming**: [Dash Bootstrap Components](https://dash-bootstrap-components.opensource.faculty.ai/)
*   **Data Handling**: Pandas, NumPy
*   **Backend & DB Integration**: SQLAlchemy (stateful PRO tracking)
*   **Live APIs**: OpenWeather, AQICN

---

## 🚀 Getting Started

### 1. Prerequisites

Ensure you have Python 3.8+ installed on your system.

### 2. Installation

Clone or download the repository, navigate into the directory, and install dependencies using `pip`:

```bash
git clone <repository_url>
cd "Breath easy"
pip install -r requirements.txt
```

### 3. Configuration & Live Data (Optional)

By default, the application runs via **Demo Mode** using `data/mock_data.py`. To connect to live weather and air quality APIs, provide valid API keys in `config.py`:

```python
# config.py
OPENWEATHER_API_KEY = "your_openweather_api_key"
AQICN_TOKEN = "your_aqicn_api_token"
```

*Note: Once these tokens are provided, the app will dynamically switch from Demo data to Live tracking.*

### 4. Running the Dashboard

To start the BreathEasy ecosystem locally:

```bash
python app.py
```

Open a web browser and navigate to: `http://127.0.0.1:8050/`

---

## 📂 Project Structure

```
.
├── app.py                     # Main Dash application and routing entry point
├── config.py                  # API tokens, risk weights, scoring bounds, and configuration
├── requirements.txt           # Python application dependencies
├── research_paper.md          # Comprehensive academic literature review
├── data/                      # Backend data models and components
│   ├── api_client.py          # Fetches external data (AQI, weather)
│   ├── database.py            # Manages stateful patient-reported outcomes
│   ├── mock_data.py           # Demo mode generator and simulations
│   ├── risk_engine.py         # Transparent, rule-based algorithmic scoring
│   └── suggestions.py         # Dynamic clinical recommendations and suggestions
├── pages/                     # Frontend views
│   ├── home.py                # Homepage view
│   ├── patient.py             # Individual patient risk tracker & actionable suggestions
│   ├── city.py                # City-wide pollutant tracking and map visualization
│   └── trends.py              # Data trends over time
└── scripts/
    └── validate_model.py      # automated validation suite for the risk engine
```

---

## 🔬 Model Validation

To test the risk scoring matrix and validate sensitivity in detecting exacerbation thresholds manually, run the provided automated simulation:

```bash
python scripts/validate_model.py
```

---

## 📚 Academic Documentation

Refer to the included `research_paper.md` inside this repo context. The framework logic, scoring structure, and system architecture are heavily justified by empirical research formatted directly for IEEE academic guidelines.
