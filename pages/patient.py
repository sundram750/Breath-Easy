"""BreathEasy — Patient Dashboard with Personalized Suggestions"""
import dash
from dash import html, dcc, callback, Input, Output
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
from data.api_client  import get_city_conditions
from data.risk_engine import calculate_risk
from data.suggestions import get_suggestions
from data.mock_data   import get_forecast, CITY_DATA
from config import CITIES

dash.register_page(__name__, path="/patient", name="Patient Dashboard", title="BreathEasy — My Dashboard")


# ── Helpers ─────────────────────────────────────────────────────────────────

def make_gauge(score_pct, color):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score_pct,
        number={"suffix": "%", "font": {"size": 42, "color": color, "family": "Inter"}},
        gauge={
            "axis":    {"range": [0, 100], "tickcolor": "#4a5a74", "tickfont": {"color": "#4a5a74", "size": 10}},
            "bar":     {"color": color, "thickness": 0.75},
            "bgcolor": "rgba(0,0,0,0)", "borderwidth": 0,
            "steps": [
                {"range": [0,  30], "color": "rgba(0,200,81,.1)"},
                {"range": [30, 55], "color": "rgba(255,187,51,.1)"},
                {"range": [55, 75], "color": "rgba(255,107,53,.1)"},
                {"range": [75,100], "color": "rgba(229,57,53,.1)"},
            ],
            "threshold": {"line": {"color": color, "width": 4}, "thickness": 0.8, "value": score_pct},
        },
        domain={"x": [0, 1], "y": [0, 1]},
    ))
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      margin=dict(l=30, r=30, t=10, b=10), height=240,
                      font={"color": "#e8edf8", "family": "Inter"})
    return fig


def make_forecast_chart(forecast):
    dates  = [f["day"]        for f in forecast]
    scores = [f["risk_score"] for f in forecast]
    colors = [f["tier_color"] for f in forecast]

    fig = go.Figure()

    # Shaded tier bands
    for (y0, y1, clr) in [(0,30,"rgba(0,200,81,.08)"),(30,55,"rgba(255,187,51,.08)"),
                           (55,75,"rgba(255,107,53,.08)"),(75,100,"rgba(229,57,53,.08)")]:
        fig.add_hrect(y0=y0, y1=y1, fillcolor=clr, line_width=0)

    # Line + markers
    fig.add_trace(go.Scatter(
        x=dates, y=scores, mode="lines+markers",
        line=dict(color="#00c9ff", width=2.5, shape="spline"),
        marker=dict(size=10, color=colors, line=dict(color="#0a0f1e", width=2)),
        hovertemplate="<b>%{x}</b><br>Risk: %{y:.1f}%<extra></extra>",
    ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=30, b=10), height=220,
        font={"color": "#e8edf8", "family": "Inter"},
        title=dict(text="7-Day Risk Forecast", font=dict(size=13, color="#8b9bb4"), x=0),
        xaxis=dict(showgrid=False, color="#4a5a74"),
        yaxis=dict(range=[0, 100], showgrid=True, gridcolor="rgba(255,255,255,0.05)",
                   ticksuffix="%", color="#4a5a74"),
        showlegend=False,
    )
    return fig


def render_suggestion(sug: dict, tier: str) -> html.Div:
    prec_items = [html.Div(f"• {p}", className="precaution-item") for p in sug.get("precautions", [])]
    children = [
        html.Div(sug["headline"],  className="suggestion-headline"),
        html.Div(sug["summary"],   className="suggestion-summary"),
        html.Div([
            html.Div([html.Span("🏃 Activity",  className="suggestion-key"), html.Span(sug["outdoor"],   className="suggestion-val")], className="suggestion-row"),
            html.Div([html.Span("💊 Medication", className="suggestion-key"), html.Span(sug["medication"],className="suggestion-val")], className="suggestion-row"),
        ]),
    ]
    if prec_items:
        children += [
            html.P("Precautions", style={"fontSize":"0.78rem","color":"#8b9bb4","textTransform":"uppercase","letterSpacing":".5px","fontWeight":"600","marginTop":"12px","marginBottom":"6px"}),
            html.Div(prec_items),
        ]
    if sug.get("emergency"):
        children.append(html.Div("🚨 Emergency contacts prepared. Call 102 or 112 if breathing difficulty occurs.", className="emergency-banner"))

    return html.Div(children, className=f"suggestion-box {tier}")


# ── Layout ───────────────────────────────────────────────────────────────────

RADIO_STYLE = {"marginBottom":"14px"}

layout = html.Div([
    dbc.Container([
        html.Div([
            html.H1("👤 My Dashboard", style={"fontSize":"2rem","fontWeight":"800","marginBottom":"6px"}),
            html.P("Your personalized asthma risk assessment and health guidance.", style={"color":"#8b9bb4"}),
        ], className="page-header"),

        dbc.Row([
            # ── Left: Profile form ───────────────────────────────────────────
            dbc.Col([
                html.Div([
                    html.P("Patient Profile", className="section-header"),

                    html.Label("Your Name"),
                    dcc.Input(id="pat-name", value="Patient", type="text", className="profile-name-input", debounce=True),

                    html.Label("City", style={"marginTop":"14px"}),
                    dcc.Dropdown(id="pat-city", options=[{"label":c,"value":c} for c in CITIES],
                                 value="Delhi", clearable=False),

                    html.Label("Age Group", style={"marginTop":"14px"}),
                    dcc.RadioItems(id="pat-age",
                        options=[{"label":"🧒 Child (≤12)","value":"child"},
                                 {"label":"🧑 Teen (13–17)","value":"teen"},
                                 {"label":"👨 Adult (18–60)","value":"adult"},
                                 {"label":"👴 Senior (60+)","value":"senior"}],
                        value="adult",
                        inputStyle={"marginRight":"6px"},
                        labelStyle={"display":"block","marginBottom":"6px","fontSize":"0.88rem","color":"#c0cbdf"},
                    ),

                    html.Label("Asthma Severity", style={"marginTop":"14px"}),
                    dcc.RadioItems(id="pat-severity",
                        options=[{"label":"🟢 Mild","value":"mild"},
                                 {"label":"🟡 Moderate","value":"moderate"},
                                 {"label":"🔴 Severe","value":"severe"}],
                        value="moderate",
                        inputStyle={"marginRight":"6px"},
                        labelStyle={"display":"block","marginBottom":"6px","fontSize":"0.88rem","color":"#c0cbdf"},
                    ),

                    html.Label("Medication Type", style={"marginTop":"14px"}),
                    dcc.RadioItems(id="pat-meds",
                        options=[{"label":"None prescribed","value":"none"},
                                 {"label":"Reliever only","value":"reliever_only"},
                                 {"label":"Controller + Reliever","value":"controller_reliever"}],
                        value="reliever_only",
                        inputStyle={"marginRight":"6px"},
                        labelStyle={"display":"block","marginBottom":"6px","fontSize":"0.88rem","color":"#c0cbdf"},
                    ),
                ], className="profile-card"),

                # ── Daily Log Check-In ──
                html.Div([
                    html.P("📋 Daily Check-In", className="section-header"),
                    html.P("Log symptoms to personalize your risk threshold.", style={"fontSize":"0.85rem", "color":"#8b9bb4", "marginBottom":"14px"}),
                    
                    html.Label("Rescue Inhaler Uses Today"),
                    dcc.Input(id="log-inhaler", type="number", min=0, max=20, value=0, className="profile-name-input", style={"marginBottom":"10px"}),
                    
                    html.Label("Symptom Severity (1-10)", style={"marginTop":"14px"}),
                    dcc.Slider(id="log-symptom", min=1, max=10, step=1, value=1, marks={1:'', 5:'5', 10:''}),
                    
                    html.Label("Peak Expiratory Flow (PEF) - L/min", style={"marginTop":"14px"}),
                    dcc.Input(id="log-pef", type="number", placeholder="Optional", className="profile-name-input"),
                    
                    dbc.Button("Submit Daily Log", id="submit-log-btn", color="primary", className="mt-3 w-100", style={"fontWeight":"600"}),
                    html.Div(id="log-status", className="mt-2", style={"fontSize":"0.85rem", "textAlign":"center", "color":"#00c851"})
                ], className="profile-card", style={"marginTop":"16px"}),
            ], md=4),

            # ── Right: Gauge + conditions ────────────────────────────────────
            dbc.Col([
                dbc.Row([
                    dbc.Col([
                        html.Div([
                            html.Div(id="pat-gauge-title", style={"textAlign":"center","color":"#8b9bb4","fontSize":"0.78rem","textTransform":"uppercase","letterSpacing":"0.5px","paddingTop":"12px"}),
                            dcc.Graph(id="pat-gauge", config={"displayModeBar":False}),
                            html.Div(id="pat-risk-badge", style={"textAlign":"center","paddingBottom":"12px"}),
                        ], className="gauge-wrapper"),
                    ], md=6),
                    dbc.Col([
                        dbc.Row([
                            dbc.Col(html.Div(id="pat-aqi-card"),  xs=12, className="mb-2"),
                            dbc.Col(html.Div(id="pat-temp-card"), xs=12, className="mb-2"),
                            dbc.Col(html.Div(id="pat-hum-card"),  xs=12),
                        ]),
                    ], md=6),
                ], className="g-2 mb-3"),

                # Suggestion box
                html.P("🩺 Personalized Health Guidance", className="section-header"),
                html.Div(id="pat-suggestion"),

                # Forecast
                html.Div(id="pat-forecast-chart", className="chart-container mt-3"),
            ], md=8),
        ], className="g-3"),
    ], fluid=False),
], className="page-body")


# ── Callback ─────────────────────────────────────────────────────────────────

@callback(
    Output("pat-gauge",         "figure"),
    Output("pat-gauge-title",   "children"),
    Output("pat-risk-badge",    "children"),
    Output("pat-aqi-card",      "children"),
    Output("pat-temp-card",     "children"),
    Output("pat-hum-card",      "children"),
    Output("pat-suggestion",    "children"),
    Output("pat-forecast-chart","children"),
    Input("pat-city",     "value"),
    Input("pat-age",      "value"),
    Input("pat-severity", "value"),
    Input("pat-meds",     "value"),
    Input("pat-name",     "value"),
)
def update_patient(city, age, severity, meds, name):
    name = name or "Patient"
    cond = get_city_conditions(city)
    
    patient_id = None
    try:
        from data.database import get_db, Patient
        db = get_db()
        pat = db.query(Patient).filter(Patient.name == name).first()
        if not pat:
            pat = Patient(name=name, city=city, age_group=age, severity=severity, medication=meds)
            db.add(pat)
            db.commit()
            db.refresh(pat)
        else:
            pat.city = city
            pat.age_group = age
            pat.severity = severity
            pat.medication = meds
            db.commit()
        patient_id = pat.id
    except Exception:
        pass

    r    = calculate_risk(cond["pm25"], cond["pm10"], cond["no2"], cond["o3"], cond["pollen"], cond["temp"], cond["humidity"], patient_id=patient_id)
    sug  = get_suggestions(r["tier"], age, severity, meds)

    gauge = make_gauge(r["score_pct"], r["tier_color"])
    title = f"{name}'s Risk — {city}"
    badge = html.Span(f"{r['tier_emoji']} {r['tier_label']}", className=f"risk-badge risk-{r['tier']}")

    def mini(icon, val, lbl):
        return html.Div([
            html.Div(icon, className="metric-icon", style={"fontSize":"1.2rem","marginBottom":"4px"}),
            html.Div(val,  className="metric-value", style={"fontSize":"1.4rem"}),
            html.Div(lbl,  className="metric-label"),
        ], className="metric-card")

    aqi_c  = mini("💨", str(cond["aqi"]),        "AQI")
    temp_c = mini("🌡️", f"{cond['temp']}°C",    "Temp")
    hum_c  = mini("💧", f"{cond['humidity']}%", "Humidity")

    suggestion_el = render_suggestion(sug, r["tier"])

    fc  = get_forecast(city)
    fcg = dcc.Graph(figure=make_forecast_chart(fc), config={"displayModeBar":False})

    return gauge, title, badge, aqi_c, temp_c, hum_c, suggestion_el, fcg

@callback(
    Output("log-status", "children"),
    Input("submit-log-btn", "n_clicks"),
    dash.State("pat-name", "value"),
    dash.State("log-inhaler", "value"),
    dash.State("log-symptom", "value"),
    dash.State("log-pef", "value"),
    prevent_initial_call=True
)
def save_daily_log(n_clicks, name, inhaler, symptom, pef):
    if not name: return "Please enter profile name."
    try:
        from data.database import get_db, Patient, DailyLog
        db = get_db()
        pat = db.query(Patient).filter(Patient.name == name).first()
        if not pat:
            return "Profile not found. Please wait 2 seconds."
        
        log = DailyLog(
            patient_id=pat.id,
            inhaler_uses=inhaler or 0,
            symptom_severity=symptom or 1,
            pef_reading=pef
        )
        db.add(log)
        db.commit()
        return "Log saved! Future risk thresholds calibrated."
    except Exception as e:
        return "Error saving log."
