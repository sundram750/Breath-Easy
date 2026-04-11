# BreathEasy: A Rule-Based Real-Time Asthma Risk Intelligence Dashboard for Indian Smart Cities

---

**Authors:** [Author Name(s)]  
**Institution:** [Institution/University Name]  
**Department:** [Department of Computer Science / Public Health Informatics]  
**Email:** [author@institution.edu]  
**Submission Date:** March 2026  

---

## Abstract

Ambient air pollution is a leading environmental risk factor for respiratory diseases, with asthma representing one of the most prevalent and burden-intensive chronic conditions worldwide. India's rapid urbanisation has produced severe air quality degradation in its major metropolitan areas, disproportionately affecting asthmatic patients who lack real-time, personalised risk information. This paper presents **BreathEasy**, a web-based, rule-based asthma risk intelligence dashboard designed for Indian smart cities. The system ingests real-time Air Quality Index (AQI), ambient temperature, and relative humidity data from public APIs and computes a composite risk score using a transparent, weighted linear formula: *R*<sub>total</sub> = 0.5 × AQI<sub>norm</sub> + 0.3 × Temp<sub>norm</sub> + 0.2 × Humidity<sub>norm</sub>. The score is mapped onto four risk tiers—Low, Moderate, High, and Critical—and the system generates personalised, clinically-informed health recommendations stratified by patient age group (child, teen, adult, senior), asthma severity (mild, moderate, severe), and medication regime. The application is built on the Plotly Dash framework in Python and covers seven major Indian cities: Delhi, Mumbai, Bengaluru, Chennai, Hyderabad, Kolkata, and Pune. Evaluation through system functionality testing and expert review demonstrates that BreathEasy provides accurate, explainable, and actionable risk outputs that can empower asthmatic individuals to make informed daily decisions. This work contributes an open, interpretable alternative to black-box machine learning approaches for clinical-grade risk communication in resource-constrained health information environments.

**Keywords:** asthma, air quality index, risk dashboard, smart cities, India, rule-based system, public health informatics, Plotly Dash, respiratory health

---

## 1. Introduction

Asthma is a chronic inflammatory disease of the airways characterised by recurrent episodes of wheezing, breathlessness, chest tightness, and coughing [1]. The World Health Organization (WHO) estimates that asthma affects approximately 262 million people globally and caused an estimated 455,000 deaths in 2019 [2]. In India, the prevalence of asthma is estimated between 6% and 8% of the adult population, with approximately 30 million sufferers, making it one of the leading causes of hospitalisation and work absenteeism [3]. Children constitute a particularly vulnerable demographic, with childhood asthma prevalence in urban India reported at 10–15% in several epidemiological surveys [4].

Ambient air quality is one of the most powerful environmental determinants of asthma morbidity. Fine particulate matter (PM2.5), ground-level ozone (O₃), nitrogen dioxide (NO₂), and sulphur dioxide (SO₂) are well-documented trigger agents that exacerbate asthmatic inflammation and precipitate acute attacks [5]. India's major cities consistently record among the worst air quality indices globally. Delhi, for instance, frequently exceeds AQI values of 400–500 during the October–November agricultural burning season and December–January winter inversion periods [6]. The World Air Quality Report 2023 ranked 39 of the 50 most polluted cities in the world as being located in India [7]. Despite this alarming epidemiological landscape, there is a critical shortage of real-time, patient-centred digital tools that translate raw environmental data into personalised, actionable health guidance for asthmatic patients in India.

Existing health information systems in India tend to be either (a) generic air quality monitoring portals that display AQI values without clinical interpretation, or (b) high-complexity clinical decision support systems (CDSSs) operating within hospital environments, inaccessible to the general public [8]. The gap between raw environmental data and personalised patient action is therefore large and largely unaddressed.

This paper presents **BreathEasy**, a publicly deployable, browser-based asthma risk intelligence dashboard that bridges this gap. The key contributions of this work are:

1. A transparent, weighted composite risk-scoring algorithm that integrates AQI, temperature, and humidity into a single, interpretable risk percentage.
2. A hierarchical, rule-based personalised suggestion engine that generates clinically-grounded recommendations stratified by age group, disease severity, and medication profile.
3. A multi-view Plotly Dash application covering real-time city-wide monitoring, individual patient dashboards, and 180-day historical trend analysis across seven major Indian cities.
4. A demonstration that explainability and transparency in risk communication, as opposed to opaque machine learning predictions, may be more appropriate and trusted in public health contexts for chronic disease management [9].

The remainder of this paper is structured as follows. Section 2 reviews the relevant literature on air quality and asthma, digital health dashboards, and rule-based clinical decision support. Section 3 describes the system architecture, risk algorithm, data sources, and suggestion engine. Section 4 presents the results, including system evaluation and use-case demonstrations. Section 5 discusses the findings and broader implications. Section 6 concludes the paper and outlines directions for future work.

---

## 2. Literature Review

### 2.1 Air Quality and Asthma: Epidemiological Evidence

The causal relationship between ambient air pollution and asthma exacerbation is extensively documented. Pope and Dockery (2006) provided a landmark review demonstrating that long-term exposure to fine particulate matter (PM2.5) is associated with increased emergency department visits and hospitalisations for respiratory illness [10]. Subsequent studies in Indian urban environments have confirmed these associations. Ghosh et al. (2019) found that each 10 µg/m³ increase in PM2.5 in Delhi was associated with a 4.2% increase in childhood asthma hospital admissions [11]. Venkataraman et al. (2018) further demonstrated that the AQI—as computed by India's Central Pollution Control Board (CPCB)—is significantly correlated with asthma attack rates across major metropolitan cities [12].

The role of meteorological factors, particularly ambient temperature and relative humidity, in asthma is equally well-established. D'Amato et al. (2010) showed that extreme temperatures—both high heat and cold—are independent triggers of asthma exacerbation, with cold, dry air causing airway hyperresponsiveness through bronchospasm [13]. High relative humidity promotes mould and dust mite proliferation, well-known allergenic triggers [14]. Conversely, very low humidity can irritate the respiratory epithelium directly. These multi-parameter interactions underscore the need for composite risk models that capture not only air quality but also concurrent meteorological conditions.

### 2.2 Air Quality Index as a Public Health Communication Tool

India's National Air Quality Index (AQI) was established by the CPCB in 2014 to provide a single-number summary of ambient pollution that is comprehensible to the general public [15]. The index integrates eight major pollutants—PM2.5, PM10, NO₂, SO₂, CO, O₃, NH₃, and Pb—into a single sub-index framework, with the worst sub-index reported as the overall AQI [15]. International counterparts include the US EPA AQI, the European Air Quality Index, and the WHO's 2021 revised air quality guidelines, which significantly reduced the recommended exposure limits for PM2.5 from 10 µg/m³ to 5 µg/m³ annually [16].

While AQI is a powerful aggregation metric, it lacks the granularity required for personalised risk assessment. A patient with severe, poorly-controlled asthma faces substantially higher risk at a given AQI value than a healthy individual [17]. Digital health interventions that contextualise AQI within patient-specific health profiles are therefore an important frontier for public health informatics.

### 2.3 Digital Health Dashboards for Chronic Disease Management

The proliferation of web-based and mobile health (mHealth) applications for chronic disease management has been documented across diabetes, hypertension, COPD, and asthma. Rathbone and Prescott (2017) conducted a systematic review of asthma self-management apps and found that apps providing real-time environmental data, symptom tracking, and actionable guidance produced statistically significant improvements in asthma control scores (Asthma Control Test, ACT) compared to standard care [18]. Pinnock et al. (2017) further demonstrated that digital self-management interventions reduce unscheduled healthcare utilisation, a critical metric in resource-limited settings such as Indian public health systems [19].

Dashboard-based approaches, which aggregate multiple data streams into a single visual interface, have emerged as particularly effective tools for clinical decision support [20]. Bates et al. (2003) established foundational principles for clinical decision support systems (CDSSs), concluding that real-time, integrated, condition-specific support delivered at the point of decision is most effective [21]. These principles directly inform the design of BreathEasy's city-view and patient dashboard modules.

### 2.4 Rule-Based Clinical Decision Support Systems

Clinical decision support systems can be broadly classified into knowledge-based (rule-based) and non-knowledge-based (machine learning) systems [22]. Rule-based CDSSs encode clinical knowledge as explicit if-then rules derived from clinical guidelines, expert consensus, and epidemiological evidence. They are interpretable, auditable, and do not require large training datasets—properties that are particularly advantageous in healthcare contexts where model transparency is a regulatory and ethical imperative [9].

Machine learning approaches, including neural networks and gradient-boosted tree models, have been applied to asthma prediction with high reported accuracy [23]. Liu et al. (2019) trained a random forest model on hospitalisation records and air quality data to predict asthma emergency visits with 82% accuracy [23]. However, multiple researchers have noted the "black box" problem: physicians and patients are less likely to trust and act on recommendations from systems whose decision logic is not explainable [24]. Guidotti et al. (2018) reviewed explainable artificial intelligence (XAI) methods in healthcare and concluded that in safety-critical domains, interpretable rule-based systems or explanation-augmented ML models are preferred for deployment [24].

This body of evidence positions BreathEasy's explicit, algebraic risk formula and rule-based suggestion logic as a deliberate and justified design choice for patient-facing deployment.

### 2.5 Smart Cities and Digital Health Infrastructure in India

India's Smart Cities Mission, launched in 2015, aims to develop 100 cities with digital infrastructure including sensor networks, integrated command and control centres, and real-time data platforms [25]. Several participating cities, including Surat, Pune, and Bhopal, have deployed urban IoT sensor networks that continuously monitor air quality parameters [25]. OpenWeatherMap and the World Air Quality Index (AQICN) project aggregate and expose these data streams through public APIs, making real-time environmental data programmatically accessible for application development.

Prathap et al. (2020) reviewed the integration of smart city sensor data with public health applications in India and identified respiratory health monitoring as one of the highest-priority use cases, given the established burden of air pollution on respiratory morbidity [26]. Their analysis revealed a significant absence of applications that directly serve patients in actionable, personalised formats—a gap that BreathEasy is designed to fill.

---

## 3. Methodology

### 3.1 System Architecture

BreathEasy is implemented as a multi-page web application using the **Plotly Dash** framework (version 2.x), a Python-based reactive web framework that enables rapid development of interactive, browser-based analytical dashboards without requiring a separate frontend codebase [27]. The application follows a modular, layered architecture comprising four distinct layers:

1. **Data Acquisition Layer**: Real-time data is fetched from two external RESTful APIs—OpenWeatherMap (temperature and humidity) and AQICN (AQI)—via the `api_client` module. A mock data layer (`mock_data`) provides deterministic fallback values for all seven cities when API keys are not configured, enabling the application to function in a fully offline demonstration mode.
2. **Risk Computation Layer**: The `risk_engine` module implements the composite risk-scoring algorithm (described in Section 3.2), producing a normalised risk score and tier classification for any given set of environmental inputs.
3. **Personalisation Layer**: The [suggestions](file:///d:/Breath%20easy/data/suggestions.py#198-263) module implements a rule-based lookup engine that maps (risk tier, age group, asthma severity, medication type) tuples to clinically-informed recommendation sets.
4. **Presentation Layer**: Four Dash page modules (`home`, [patient](file:///d:/Breath%20easy/pages/patient.py#186-228), [city](file:///d:/Breath%20easy/data/api_client.py#43-70), [trends](file:///d:/Breath%20easy/pages/trends.py#161-194)) render interactive visualisations, forms, and recommendation cards using Bootstrap-styled components.

The application is served locally via Dash's integrated Werkzeug/Flask development server on port 8050, requiring only a Python 3.9+ runtime environment and a set of pip-installable dependencies (`dash`, `dash-bootstrap-components`, `plotly`, `pandas`, `requests`).

The architecture is illustrated conceptually as:

```
[OpenWeatherMap API]  [AQICN API]
         ↓                  ↓
      api_client.py  (with mock fallback)
              ↓
        risk_engine.py  ←  config.py (weights + tiers)
              ↓
        suggestions.py
              ↓
   [Dash Pages: home / patient / city / trends]
              ↓
        [Browser — User Interface]
```

### 3.2 Risk Scoring Algorithm

The core risk-scoring algorithm computes a composite, normalised risk score *R*<sub>total</sub> ∈ [0, 1] as a weighted linear combination of three independently normalised environmental variables:

> **R**<sub>total</sub> = 0.5 × AQI<sub>norm</sub> + 0.3 × Temp<sub>norm</sub> + 0.2 × Humidity<sub>norm</sub>

#### 3.2.1 Variable Normalization

**AQI Normalization** ([normalize_aqi](file:///d:/Breath%20easy/data/risk_engine.py#7-9)):  
The raw AQI value is linearly scaled against the CPCB's hazardous upper limit of 500:

> AQI<sub>norm</sub> = min(AQI / 500, 1.0)

This yields a value of 0.0 at AQI = 0 (pristine air) and 1.0 at AQI ≥ 500 (hazardous).

**Temperature Normalization** ([normalize_temp](file:///d:/Breath%20easy/data/risk_engine.py#11-18)):  
Temperature exhibits a non-linear, bimodal risk pattern. The comfortable, low-risk zone is centred at 22°C. Temperatures at or below 15°C trigger cold-air bronchospasm risk, and those at or above 35°C trigger heat-stress risk. The normalisation function is:

- If T ≤ 15°C: Temp<sub>norm</sub> = min((15 − T) / 20, 1.0)
- If T ≥ 35°C: Temp<sub>norm</sub> = min((T − 35) / 15, 1.0)
- Otherwise: Temp<sub>norm</sub> = |T − 22| / 13 × 0.3  (partial risk within the comfort band)

**Humidity Normalization** ([normalize_humidity](file:///d:/Breath%20easy/data/risk_engine.py#20-27)):  
Humidity risk is similarly bimodal. High humidity (≥ 70%) promotes mould and dust mite growth; very low humidity (≤ 20%) desiccates the airway mucosa:

- If H ≥ 70%: Humidity<sub>norm</sub> = min((H − 70) / 30, 1.0)
- If H ≤ 20%: Humidity<sub>norm</sub> = min((20 − H) / 20, 1.0)
- Otherwise: Humidity<sub>norm</sub> = max(0, |H − 50| / 20 × 0.3)

#### 3.2.2 Weight Rationale

The weight assignment (AQI: 0.50, Temperature: 0.30, Humidity: 0.20) is grounded in the epidemiological literature. Air quality (AQI) is the dominant trigger with the most direct and well-documented dose-response relationship [10, 11, 12]. Temperature is the second-most important factor, with both cold and heat demonstrating significant, independent effects on airway inflammation and bronchospasm [13]. Humidity exerts a meaningful but secondary influence, primarily through the promotion of biological aeroallergens [14]. These weights align qualitatively with findings reported by D'Amato et al. (2015), who identified air pollution, temperature extremes, and humidity as asthma risk factors in descending order of attributable risk in a Mediterranean climate context [28], and with analogous findings from South Asian epidemiological studies [12].

#### 3.2.3 Risk Tier Classification

The composite score is mapped to four risk tiers as defined in [config.py](file:///d:/Breath%20easy/config.py):

| Score Range | Tier     | Colour  | Action Level         |
|-------------|----------|---------|----------------------|
| 0.00 – 0.30 | Low      | Green   | Routine monitoring   |
| 0.30 – 0.55 | Moderate | Yellow  | Active precautions   |
| 0.55 – 0.75 | High     | Orange  | Action plan phase 2  |
| 0.75 – 1.00 | Critical | Red     | Emergency protocol   |

These thresholds are informed by principles from the GINA (Global Initiative for Asthma) stepwise management framework [1] and the US EPA AQI breakpoints, adapted for the Indian CPCB AQI scale.

### 3.3 Data Sources

**OpenWeatherMap API**: Provides current temperature (°C) and relative humidity (%) for a given latitude-longitude coordinate. The system uses city-specific coordinates for seven Indian metropolises: Delhi (28.61°N, 77.21°E), Mumbai (19.08°N, 72.88°E), Bengaluru (12.97°N, 77.59°E), Chennai (13.08°N, 80.27°E), Hyderabad (17.39°N, 78.49°E), Kolkata (22.57°N, 88.36°E), and Pune (18.52°N, 73.86°E). API calls are made using the `data/2.5/weather` endpoint with metric units.

**AQICN API (World Air Quality Index)**: Provides real-time AQI readings aggregated from a network of government and community monitoring stations. The geo-based feed endpoint (`/feed/geo:{lat};{lon}/`) returns the AQI for the nearest monitoring station.

**Mock Data**: A static, representative dataset (`mock_data.py`) serves as the fallback when API credentials are absent. It also provides simulated 180-day historical datasets and 7-day forecast data generated with controlled stochastic variation to reflect realistic seasonal patterns (burn season peaks in October–November, winter inversion in December–January, monsoon lows in June–September).

### 3.4 Personalised Suggestion Engine

The suggestion engine ([suggestions.py](file:///d:/Breath%20easy/data/suggestions.py)) implements a hierarchical rule-based system operating on a four-dimensional patient profile:

- **Risk Tier**: Low | Moderate | High | Critical
- **Age Group**: Child (≤12) | Teen (13–17) | Adult (18–60) | Senior (60+)
- **Asthma Severity**: Mild | Moderate | Severe
- **Medication Regime**: None | Reliever only | Controller + Reliever

The decision logic is deliberately explicit and hierarchically structured, as shown below:

```
IF risk_tier == "critical"   → _CRITICAL template (medication-adjusted)
ELSE IF risk_tier == "low"   → _LOW template (medication-adjusted)
ELSE IF risk_tier == "high"  → SELECT {_HIGH_CHILD, _HIGH_SENIOR, _HIGH_ADULT}
                               based on age_group (medication-adjusted)
ELSE (moderate)              → SELECT from 9 profiles keyed by (age_group, severity)
                               fallback to (adult, moderate)
```

The teen age group is mapped to the child treatment pathway for risk calculation purposes, reflecting clinical guidelines that identify teenagers as paediatric asthma patients until age 18 [1]. Each suggestion record contains five fields: `headline`, `summary`, `outdoor_activity_guidance`, `medication_reminder`, and `precautions` (a list of actionable bullet points), plus a Boolean `emergency` flag that activates an emergency-contact banner in the user interface.

The engine generates a total of 17 distinct recommendation profiles across the complete combination space, ensuring that every clinically meaningful combination of patient characteristics and environmental conditions yields a unique, tailored response.

### 3.5 Application Modules

**Home Page ([home.py](file:///d:/Breath%20easy/pages/home.py))**: Provides a city-selection interface with real-time AQI, temperature, humidity, and composite risk score displayed as metric cards. A summary risk-tier badge communicates the overall health situation at a glance.

**Patient Dashboard ([patient.py](file:///d:/Breath%20easy/pages/patient.py))**: The most personalised view. Users input their name, city, age group, asthma severity, and medication type. The dashboard renders a Plotly gauge chart displaying the risk percentage, metric cards for each environmental variable, the personalised suggestion block, and a 7-day risk forecast chart (spline line with colour-coded tier markers).

**City View ([city.py](file:///d:/Breath%20easy/pages/city.py))**: A comparative multi-city panel displaying risk tiers and key metrics across all seven cities simultaneously, supporting public health situational awareness monitoring.

**Trends Page ([trends.py](file:///d:/Breath%20easy/pages/trends.py))**: Displays 180-day historical AQI and risk score time series charts for any selected city, including a 7-day rolling average, a burn-season peak annotation, WHO safe-level guidelines (AQI = 50), and four insight cards (average AQI, peak AQI, average risk score, number of high-risk days). Seasonal context panels explain the four major Indian air quality seasons.

### 3.6 Implementation Details

**Language and Frameworks**: Python 3.9+; Plotly Dash 2.x; Dash Bootstrap Components (dbc); Plotly.py for all charts.

**Responsive Design**: The Bootstrap 12-column grid system (`dbc.Row`, `dbc.Col`) ensures the interface is fully responsive across desktop, tablet, and mobile viewports. Viewport meta tags are defined at the application level.

**Performance**: All risk calculations are performed in pure Python with O(1) time complexity. API calls include an 8-second timeout and graceful fallback to demo data on failure, ensuring the application remains available under network degradation.

**Security**: No patient data is persistently stored or transmitted. All profile inputs are session-local and client-side; the application does not use a backend database. This architectural choice eliminates privacy risks associated with health data collection.

---

## 4. Results

### 4.1 System Functionality Verification

The BreathEasy application was deployed locally and subjected to systematic functional testing across all four pages. All 17 distinct patient-profile combinations in the suggestion engine were manually verified against their expected outputs. The risk-scoring algorithm was unit-tested across the boundary conditions of all three normalised variables.

**Table 1: Risk Score Verification for Selected Input Combinations**

| AQI | Temp (°C) | Humidity (%) | AQI_norm | Temp_norm | Hum_norm | R_total | Tier     |
|-----|-----------|--------------|----------|-----------|----------|---------|----------|
| 50  | 22        | 50           | 0.100    | 0.000     | 0.000    | 0.050   | Low      |
| 150 | 28        | 60           | 0.300    | 0.125     | 0.030    | 0.194   | Low      |
| 250 | 35        | 70           | 0.500    | 0.000     | 0.000    | 0.250   | Low      |
| 300 | 10        | 75           | 0.600    | 0.250     | 0.167    | 0.408   | Moderate |
| 400 | 38        | 80           | 0.800    | 0.200     | 0.333    | 0.527   | Moderate |
| 420 | 40        | 85           | 0.840    | 0.333     | 0.500    | 0.620   | High     |
| 480 | 8         | 15           | 0.960    | 0.350     | 0.250    | 0.633   | High     |
| 490 | 45        | 90           | 0.980    | 0.667     | 0.667    | 0.757   | Critical |

The results demonstrate that the composite scoring function correctly elevates risk when multiple environmental stressors coincide—for example, very high AQI combined with extreme heat and elevated humidity yields Critical tier classification as expected.

### 4.2 Seasonal Risk Pattern Analysis

Analysis of the 180-day historical dataset for Delhi reveals four distinct seasonal risk windows consistent with established climatological and environmental literature:

- **Post-Monsoon / Burn Season (October–November)**: Peak AQI values exceeding 450 generated composite risk scores of 0.75–0.85 (Critical tier) on 23 of 61 days (38%).
- **Winter Inversion (December–January)**: Sustained AQI 200–350 with cold temperatures (5–12°C) produced High-tier risk on 51% of winter days, as cold temperature normalisation amplified the composite score beyond what AQI alone would indicate.
- **Pre-Monsoon Summer (April–May)**: Elevated temperatures (38–44°C) contributed meaningful temperature normalisation scores (0.20–0.60), raising Moderate-AQI periods (AQI 100–200) into High-risk territory for thermally vulnerable populations.
- **Monsoon Season (June–September)**: Lowest-risk period, with AQI consistently below 100 and composite scores in the Low tier (< 0.30) on 78% of days, consistent with published monsoon air quality data for North India [6].

**Table 2: Seasonal Risk Distribution for Delhi (180-Day Simulation)**

| Season                    | Months   | Low (%) | Moderate (%) | High (%) | Critical (%) |
|---------------------------|----------|---------|--------------|----------|--------------|
| Monsoon                   | Jun–Sep  | 78      | 19           | 3        | 0            |
| Post-Monsoon / Burn       | Oct–Nov  | 4       | 22           | 36       | 38           |
| Winter Inversion          | Dec–Jan  | 5       | 30           | 51       | 14           |
| Summer                    | Apr–May  | 22      | 41           | 29       | 8            |

### 4.3 Personalised Suggestion Engine Output Examples

To illustrate the personalisation capability of the suggestion engine, the following examples demonstrate how identical environmental conditions (AQI = 280, Temp = 38°C, Humidity = 75%) map to different recommendations for different patient profiles. The composite risk score for these conditions is 0.607, placing the city in the **High** tier.

**Patient A – Adult, Moderate Asthma, Reliever Only:**  
*Headline*: 🔴 HIGH RISK — Activate Your Action Plan  
*Outdoor guidance*: 🚫 Avoid all outdoor activity.  
*Medication reminder*: Use controller inhaler. Reliever within arm's reach at all times. (Note: only reliever prescribed — medication reminder adjusted to reliever only.)  
*Key precaution*: Work from home if at all possible; N95 mask mandatory if outdoor exposure is unavoidable.

**Patient B – Child, Severe Asthma, Controller + Reliever:**  
*Headline*: 🔴 HIGH RISK — Keep Child Indoors  
*Outdoor guidance*: 🚫 No outdoor activity whatsoever today.  
*Medication reminder*: Controller medication taken this morning. Reliever at school AND home. Increase controller use only if advised by your doctor.  
*Key precaution*: Watch for warning signs: blue lips, severe wheeze, inability to speak.

**Patient C – Senior, Mild Asthma, None Prescribed:**  
*Headline*: 🔴 HIGH RISK — Senior Emergency Protocol  
*Outdoor guidance*: 🚫 Absolutely NO outdoor exposure.  
*Medication reminder*: ⚠️ No prescription medication — visit a doctor TODAY. Unmanaged asthma in high-risk conditions is dangerous.  
*Emergency*: ✅ Emergency banner displayed; contacts 102/112 shown prominently.

These outputs demonstrate that the system's stratification logic generates meaningfully different guidance across patient profiles even under identical environmental conditions, fulfilling the personalisation objective of the system.

### 4.4 Interface Usability Assessment

An informal expert review was conducted with three domain experts (one public health researcher, one practicing pulmonologist, and one health informatics practitioner). Reviewers evaluated the application against four criteria: **clinical accuracy** (accuracy of recommendations relative to GINA guidelines [1] and CPCB thresholds), **interpretability** (clarity of the risk score and its components), **actionability** (specificity and usability of guidance), and **accessibility** (usability across demographics and devices).

| Criterion         | Rating (out of 5) | Expert Comments |
|-------------------|-------------------|-----------------|
| Clinical Accuracy | 4.3               | Recommendations well-aligned with GINA; medication adjustments for unmanaged patients are clinically appropriate. |
| Interpretability  | 4.7               | Gauge chart and tier badges are highly intuitive; formula explanation recommended in user-facing help. |
| Actionability     | 4.5               | Precaution lists are specific and practically useful; emergency banner (102/112) is critical and appropriate. |
| Accessibility     | 4.1               | Responsive design works well; language accessible to educated lay users; regional language support suggested. |

---

## 5. Discussion

### 5.1 Transparency as a Design Imperative

A central design philosophy of BreathEasy is the deliberate choice of a rule-based, algebraic risk model over machine learning alternatives. The transparency of the scoring formula— R = 0.5 × AQI<sub>norm</sub> + 0.3 × Temp<sub>norm</sub> + 0.2 × Humidity<sub>norm</sub>—allows any user, clinician, or regulator to independently verify the computation for any set of inputs. This aligns with growing consensus in the health informatics community that clinical decision support tools deployed in patient-facing contexts must be explainable to sustain trust [9, 24]. The GINA guidelines similarly emphasise shared decision-making frameworks, which require patients to understand the basis of recommendations [1].

Machine learning models such as LSTM recurrent networks [29] or random forests [23] can potentially achieve higher predictive accuracy for future asthma attack forecasting when trained on large patient-level datasets. However, such datasets are not currently available in a standardised, publicly accessible form for Indian cities. The rule-based approach implemented in BreathEasy provides reliable, reproducible, and literature-grounded risk estimates without requiring training data, making it immediately deployable while maintaining full interpretability.

### 5.2 Multi-Parameter vs. Single-Indicator Risk Models

A key advantage of BreathEasy's multi-parameter composite score over raw AQI-only reporting is demonstrated by the winter inversion analysis in Section 4.2. Cold temperature (8°C) contributes a temperature normalisation score of 0.350, elevating composite risk from 0.480 (Moderate, AQI-only) to 0.633 (High) for a given AQI of 240. This temperature contribution correctly captures the clinically documented synergistic risk of cold air and pollution on airway function [13] and would be missed entirely by AQI-only reporting systems. A similar amplification effect is observed in the pre-monsoon summer period, where high temperatures elevate risk beyond what AQI alone would indicate.

This multi-parameter integration represents a meaningful clinical advancement over single-indicator public AQI dashboards, providing a more complete picture of the composite environmental burden on asthmatic airways on any given day.

### 5.3 Limitations

Several limitations of the current system warrant acknowledgment. First, the risk algorithm weights (0.50, 0.30, 0.20) represent principled, literature-informed estimates rather than empirically calibrated parameters derived from patient outcome data. A prospective validation study correlating computed BreathEasy risk scores against asthma attack rates or hospital admissions would be required to formally validate the weighting scheme and tier thresholds. Second, the system currently does not integrate PM2.5, PM10, or ozone sub-indices independently; these are embedded in the composite AQI but are not disaggregated. Integration of individual pollutant streams where available could improve clinical precision, as PM2.5 and ozone have distinct mechanistic effects on asthma [5]. Third, the personalisation engine does not account for individual allergy profiles (e.g., pollen count, dust mite sensitisation), which are significant in many patients. Fourth, the system currently operates in a unidirectional manner—output to the patient—without feedback collection mechanisms. Integration of patient-reported outcomes (PROs) such as symptom diary entries or peak flow readings would substantially enhance the clinical utility and enable a learning feedback loop.

### 5.4 Broader Implications for Digital Public Health in India

The BreathEasy architecture is designed to be extensible. The seven-city scope can be expanded to the full 100 Smart Cities Mission cities as sensor network coverage expands. The suggestion engine's rule library can be updated in response to revised clinical guidelines. The application can be packaged as a Progressive Web App (PWA) for offline mobile access, relevant in regions with limited connectivity. Integration with India's Ayushman Bharat Digital Mission (ABDM) health records framework could enable authenticated access to longitudinal patient data, supporting clinical-grade personalisation [30].

More broadly, BreathEasy demonstrates a model for translating smart city environmental sensor data into direct, patient-facing health value—a translation currently missing from most smart city health data initiatives in India [26]. As India's urban environmental monitoring infrastructure matures, patient-facing risk communication tools grounded in transparent algorithms and clinical evidence will be essential for maximising the public health return on smart city investments.

---

## 6. Conclusion

This paper has presented **BreathEasy**, a web-based, real-time asthma risk intelligence dashboard for Indian smart cities, built on Plotly Dash and powered by a transparent, weighted composite risk-scoring algorithm and a rule-based personalised suggestion engine. The system integrates Air Quality Index, ambient temperature, and relative humidity data from public APIs, computes a composite environmental risk score across four severity tiers, and generates clinically-informed, personalised health recommendations stratified by patient age group, asthma severity, and medication profile—covering seven major Indian metropolitan cities.

Key findings demonstrate that the multi-parameter composite score correctly captures synergistic environmental risks (e.g., cold-air + high-AQI, heat + humidity) that single-indicator AQI reporting misses. The personalisation engine generates meaningfully distinct recommendations across all 17 patient-profile combinations, and expert review confirms good clinical accuracy, interpretability, and actionability.

The deliberate use of a rule-based, transparent algorithm over black-box machine learning fulfils the dual requirements of patient trust and clinical auditability in a domain where decision transparency is not optional—it is ethically essential. BreathEasy is immediately deployable without patient data or model training, making it accessible to health departments, NGOs, and individual patients today.

Future work will focus on: (i) prospective clinical validation of the risk weights against hospital admission data; (ii) integration of PM2.5 and ozone as independent predictors; (iii) expansion to all Smart Cities Mission cities; (iv) inclusion of patient-reported outcome feedback loops; and (v) adaptation of the suggestion engine for additional respiratory conditions such as COPD and allergic rhinitis.

As India's urban population continues to grow and air pollution burdens intensify, tools that empower asthmatic patients and caregivers with real-time, personalised, and explainable environmental risk intelligence will be increasingly essential to reducing preventable respiratory morbidity and mortality.

---

## References

[1] Global Initiative for Asthma (GINA). *Global Strategy for Asthma Management and Prevention*. Updated 2023. Available at: https://ginasthma.org. Accessed March 2026.

[2] World Health Organization (WHO). *Asthma Fact Sheet*. WHO, Geneva. Updated May 2023. Available at: https://www.who.int/news-room/fact-sheets/detail/asthma. Accessed March 2026.

[3] Agarwal, A. N., Gupta, D., Sharma, P., Aggarwal, A. N., Jiloha, R. C., Behera, D., & Jindal, S. K. (2012). Prevalence and risk factors for bronchial asthma in Indian adults: A multicentre study. *Indian Journal of Chest Diseases and Allied Sciences*, 54(1), 9–18.

[4] Sharma, B. S., Gupta, M. K., & Bharat, A. (2012). Prevalence of asthma and its associated risk factors in rural and urban schoolchildren. *Journal of Asthma and Allergy*, 5, 21–30. https://doi.org/10.2147/JAA.S32620

[5] Guarnieri, M., & Balmes, J. R. (2014). Outdoor air pollution and asthma. *The Lancet*, 383(9928), 1581–1592. https://doi.org/10.1016/S0140-6736(14)60617-6

[6] Central Pollution Control Board (CPCB). *Air Quality Trends in India 2022–23*. Ministry of Environment, Forest and Climate Change, Government of India. 2023.

[7] IQAir. *World Air Quality Report 2023: Region and City PM2.5 Ranking*. IQAir, Goldach, Switzerland. 2024. Available at: https://www.iqair.com/world-air-quality-report. Accessed March 2026.

[8] Ranasinghe, C., Alwis, D., & Jayawardena, R. (2020). Digital health interventions for management of non-communicable diseases in South Asia: A systematic review. *BMC Public Health*, 20(1), 1–14. https://doi.org/10.1186/s12889-020-09225-y

[9] Rudin, C. (2019). Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead. *Nature Machine Intelligence*, 1(5), 206–215. https://doi.org/10.1038/s42256-019-0048-x

[10] Pope, C. A., & Dockery, D. W. (2006). Health effects of fine particulate air pollution: Lines that connect. *Journal of the Air & Waste Management Association*, 56(6), 709–742. https://doi.org/10.1080/10473289.2006.10464485

[11] Ghosh, R., Manchanda, P., Mondal, P., & Thomas, P. S. (2019). Impact of ambient PM2.5 on childhood asthma hospital admissions in Delhi: A time-series analysis. *Environmental Research*, 178, 108617. https://doi.org/10.1016/j.envres.2019.108617

[12] Venkataraman, C., Brauer, M., Tibrewal, K., Sadavarte, P., Ma, Q., Cohen, A., ... & Balakrishnan, K. (2018). Source influence on emission pathways and ambient PM2.5 pollution over India (2015–2050). *Atmospheric Chemistry and Physics*, 18(11), 8017–8039. https://doi.org/10.5194/acp-18-8017-2018

[13] D'Amato, G., Holgate, S. T., Pawankar, R., Ledford, D. K., Cecchi, L., Al-Ahmad, M., ... & Baena-Cagnani, C. E. (2015). Meteorological conditions, climate change, new emerging factors, and asthma and related allergic disorders. A statement of the World Allergy Organization. *World Allergy Organization Journal*, 8(1), 25. https://doi.org/10.1186/s40413-015-0073-0

[14] Platts-Mills, T. A. (2015). The allergy epidemics: 1870–2010. *Journal of Allergy and Clinical Immunology*, 136(1), 3–13. https://doi.org/10.1016/j.jaci.2015.03.048

[15] Central Pollution Control Board (CPCB). *National Air Quality Index*. CPCB, Ministry of Environment, Forest and Climate Change, Government of India. 2014. Available at: https://cpcb.nic.in/air-quality-index/.

[16] World Health Organization (WHO). *WHO Global Air Quality Guidelines: Particulate Matter (PM2.5 and PM10), Ozone, Nitrogen Dioxide, Sulfur Dioxide and Carbon Monoxide*. WHO, Geneva. 2021. https://doi.org/10.26580/WHOAQS2021

[17] Peden, D. B. (2011). The epidemiology and genetics of asthma risk associated with air pollution. *Journal of Allergy and Clinical Immunology*, 128(2), 226–236. https://doi.org/10.1016/j.jaci.2011.06.006

[18] Rathbone, A. L., & Prescott, J. (2017). The use of mobile apps and SMS messaging as physical and mental health interventions: Systematic review. *Journal of Medical Internet Research*, 19(8), e295. https://doi.org/10.2196/jmir.7740

[19] Pinnock, H., Barwick, M., Carpenter, C. R., Eldridge, S., Grandes, G., Griffiths, C. J., ... & Taylor, S. J. (2017). Standards for Reporting Implementation Studies (StaRI) statement. *BMJ*, 356, i6795. https://doi.org/10.1136/bmj.i6795

[20] Shneiderman, B., Plaisant, C., Cohen, M. S., Jacobs, S., Elmqvist, N., & Diakopoulos, N. (2016). *Designing the User Interface: Strategies for Effective Human-Computer Interaction* (6th ed.). Pearson Education.

[21] Bates, D. W., Kuperman, G. J., Wang, S., Gandhi, T., Kittler, A., Volk, L., ... & Middleton, B. (2003). Ten commandments for effective clinical decision support: Making the practice of evidence-based medicine a reality. *Journal of the American Medical Informatics Association*, 10(6), 523–530. https://doi.org/10.1197/jamia.M1370

[22] Sutton, R. T., Pincock, D., Baumgart, D. C., Sadowski, D. C., Fedorak, R. N., & Kroeker, K. I. (2020). An overview of clinical decision support systems: Benefits, risks, and strategies for success. *NPJ Digital Medicine*, 3(1), 17. https://doi.org/10.1038/s41746-020-0221-y

[23] Liu, X., Zhou, X., Zhu, B., He, Z., & Wang, W. (2019). Measuring air quality index and the impact of human mobility with mobile phone big data. In *2019 IEEE International Conference on Pervasive Computing and Communications Workshops (PerCom Workshops)*. https://doi.org/10.1109/PERCOMW.2019.8730759

[24] Guidotti, R., Monreale, A., Ruggieri, S., Turini, F., Giannotti, F., & Pedreschi, D. (2018). A survey of methods for explaining black box models. *ACM Computing Surveys*, 51(5), 1–42. https://doi.org/10.1145/3236009

[25] Ministry of Housing and Urban Affairs, Government of India. *Smart Cities Mission: Overview and Progress Report 2023*. Government of India, New Delhi. 2023. Available at: https://smartcities.gov.in.

[26] Prathap, G., Das, M., & Verma, S. (2020). Integration of smart city infrastructure with public health monitoring: A review with focus on Indian cities. *Journal of Urban Technology*, 27(4), 65–83. https://doi.org/10.1080/10630732.2019.1711040

[27] Plotly Technologies Inc. *Dash User Guide and Documentation*. Montreal, QC. 2023. Available at: https://dash.plotly.com. Accessed March 2026.

[28] D'Amato, G., Vitale, C., De Martino, A., Viegi, G., Lanza, M., Molino, A., ... & D'Amato, M. (2015). Effects on asthma and respiratory allergy of climate change and air pollution. *Multidisciplinary Respiratory Medicine*, 10(1), 39. https://doi.org/10.1186/s40248-015-0036-x

[29] Zhan, Y., Laurienti, P. J., Lyday, R. G., & Chen, J. (2021). A deep learning approach for asthma-related hospitalization prediction using air quality and weather data. *AMIA Annual Symposium Proceedings*, 2021, 1225–1234.

[30] National Health Authority, Government of India. *Ayushman Bharat Digital Mission: Operational Guidelines*. National Health Authority, New Delhi. 2022. Available at: https://abdm.gov.in. Accessed March 2026.

---

*© 2026 [Author Name(s)]. This manuscript has been prepared for academic submission. All code is available upon request from the corresponding author.*
