"""BreathEasy — Home / Landing Page"""
import dash
from dash import html, dcc, callback, Input, Output
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
from data.api_client  import get_city_conditions
from data.risk_engine import calculate_risk
from data.mock_data   import aqi_label, CITY_DATA
from config import CITIES

dash.register_page(__name__, path="/", name="Home", title="BreathEasy — Home")


# ── Helpers ─────────────────────────────────────────────────────────────────

def make_gauge(score_pct: float, color: str) -> go.Figure:
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score_pct,
        domain={"x": [0, 1], "y": [0, 1]},
        number={"suffix": "%", "font": {"size": 44, "color": color, "family": "Inter"}},
        gauge={
            "axis": {
                "range": [0, 100],
                "tickcolor": "#4a5a74",
                "tickfont": {"color": "#4a5a74", "size": 10},
            },
            "bar": {"color": color, "thickness": 0.75},
            "bgcolor": "rgba(0,0,0,0)",
            "borderwidth": 0,
            "steps": [
                {"range": [0,  30], "color": "rgba(0,200,81,.12)"},
                {"range": [30, 55], "color": "rgba(255,187,51,.12)"},
                {"range": [55, 75], "color": "rgba(255,107,53,.12)"},
                {"range": [75,100], "color": "rgba(229,57,53,.12)"},
            ],
            "threshold": {
                "line": {"color": color, "width": 4},
                "thickness": 0.8,
                "value": score_pct,
            },
        },
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor ="rgba(0,0,0,0)",
        margin=dict(l=30, r=30, t=20, b=10),
        height=260,
        font={"color": "#e8edf8", "family": "Inter"},
    )
    return fig


def metric_card(icon, value, label, sub=""):
    return html.Div([
        html.Div(icon,  className="metric-icon"),
        html.Div(value, className="metric-value"),
        html.Div(label, className="metric-label"),
        html.Div(sub,   className="metric-sub") if sub else html.Div(),
    ], className="metric-card fade-in")


# ── Layout ───────────────────────────────────────────────────────────────────

layout = html.Div([
    dbc.Container([

        # Hero
        html.Div([
            html.H1("BreathEasy 🫁", className="hero-title"),
            html.P(
                "Real-time asthma risk intelligence for India's Smart Cities. "
                "Know your risk. Act fast. Breathe easy.",
                className="hero-tagline",
            ),

            # City selector
            html.Div([
                html.Label("Select Your City", style={"color":"#8b9bb4","fontSize":"0.8rem","fontWeight":"600","textTransform":"uppercase","letterSpacing":"0.5px","marginBottom":"8px","display":"block"}),
                dcc.Dropdown(
                    id="home-city",
                    options=[{"label": c, "value": c} for c in CITIES],
                    value="Delhi",
                    clearable=False,
                    style={"width":"280px","margin":"0 auto"},
                ),
            ], style={"marginBottom":"32px"}),
        ], className="hero-section"),

        # Metrics row
        dbc.Row([
            dbc.Col(html.Div(id="home-aqi-card"),   xs=12, sm=4),
            dbc.Col(html.Div(id="home-temp-card"),  xs=12, sm=4),
            dbc.Col(html.Div(id="home-hum-card"),   xs=12, sm=4),
        ], className="g-3 mb-4"),

        # Gauge + Risk Summary
        dbc.Row([
            dbc.Col([
                html.Div([
                    html.Div(id="home-gauge-title", style={"textAlign":"center","color":"#8b9bb4","fontSize":"0.8rem","textTransform":"uppercase","letterSpacing":"0.5px","paddingTop":"14px"}),
                    dcc.Graph(id="home-gauge", config={"displayModeBar": False}),
                    html.Div(id="home-risk-badge", style={"textAlign":"center","paddingBottom":"14px"}),
                ], className="gauge-wrapper"),
            ], md=5),

            dbc.Col([
                html.Div([
                    html.P("Today's Risk Summary", className="section-header", style={"marginBottom":"12px"}),
                    html.Div(id="home-summary-text"),
                    html.Hr(style={"borderColor":"rgba(255,255,255,0.08)","margin":"16px 0"}),
                    html.P("Algorithm", className="section-header", style={"marginBottom":"8px"}),
                    html.Div([
                        html.Span("R", style={"fontStyle":"italic"}),
                        html.Sub("base"),
                        html.Span(" = "),
                        html.Span("0.35(PM2.5) + 0.15(PM10) + 0.15(O3) + 0.1(NO2) + 0.1(Pol) + 0.1(T) + 0.05(H)", style={"color":"#00c9ff","fontWeight":"600"}),
                    ], style={"fontFamily":"monospace","fontSize":"0.75rem","background":"rgba(0,201,255,0.07)","padding":"10px 14px","borderRadius":"8px","border":"1px solid rgba(0,201,255,0.15)"}),
                    html.Div(id="home-score-breakdown", style={"marginTop":"12px"}),
                ], className="glass-card", style={"height":"100%"}),
            ], md=7),
        ], className="g-3 mb-4"),

        # Nav buttons
        dbc.Row([
            dbc.Col(dcc.Link("👤 Open Patient Dashboard", href="/patient", className="action-btn action-btn-primary"), xs="auto"),
            dbc.Col(dcc.Link("🏙️ City Comparison",       href="/city",    className="action-btn action-btn-secondary"), xs="auto"),
            dbc.Col(dcc.Link("📈 Historical Trends",      href="/trends",  className="action-btn action-btn-secondary"), xs="auto"),
        ], className="g-2 justify-content-center mb-5"),

    ], fluid=False),
], className="page-body")


# ── Callback ─────────────────────────────────────────────────────────────────

@callback(
    Output("home-aqi-card",       "children"),
    Output("home-temp-card",      "children"),
    Output("home-hum-card",       "children"),
    Output("home-gauge",          "figure"),
    Output("home-gauge-title",    "children"),
    Output("home-risk-badge",     "children"),
    Output("home-summary-text",   "children"),
    Output("home-score-breakdown","children"),
    Input("home-city", "value"),
)
def update_home(city):
    cond = get_city_conditions(city)
    r    = calculate_risk(cond["pm25"], cond["pm10"], cond["no2"], cond["o3"], cond["pollen"], cond["temp"], cond["humidity"])
    aql, aqc = aqi_label(cond["aqi"])

    aqi_card  = metric_card("💨", str(cond["aqi"]), "AQI Index", aql)
    temp_card = metric_card("🌡️", f"{cond['temp']}°C", "Temperature", "Feels like heat stress" if cond["temp"]>=35 else "")
    hum_card  = metric_card("💧", f"{cond['humidity']}%", "Humidity", "High — allergen risk" if cond["humidity"]>=70 else "")

    fig   = make_gauge(r["score_pct"], r["tier_color"])
    title = f"Risk Score — {city}"
    badge = html.Span(f"{r['tier_emoji']} {r['tier_label']}", className=f"risk-badge risk-{r['tier']}")

    # Summary text
    msgs = {
        "low":      f"🟢 {city} has good air quality today. Safe for outdoor activities.",
        "moderate": f"🟡 {city} shows moderate risk. Take standard precautions.",
        "high":     f"🔴 {city} is at HIGH risk today. Limit outdoor exposure significantly.",
        "critical": f"🚨 CRITICAL conditions in {city}. Activate emergency action plan immediately.",
    }
    summary = html.P(msgs.get(r["tier"], ""), style={"color":"#e8edf8","lineHeight":"1.6","fontSize":"0.95rem"})

    # Score breakdown
    breakdown = html.Div([
        _score_bar("PM2.5",    r["pm25_norm"], "35%", "#e53935"),
        _score_bar("PM10",     r["pm10_norm"], "15%", "#ff6b35"),
        _score_bar("Ozone",    r["o3_norm"],   "15%", "#ffbb33"),
        _score_bar("NO2",      r["no2_norm"],  "10%", "#00c9ff"),
        _score_bar("Pollen",   r["pol_norm"],  "10%", "#92d050"),
        _score_bar("Temp",     r["temp_norm"], "10%", "#00ff87"),
        _score_bar("Humidity", r["hum_norm"],  "05%", "#8b9bb4"),
    ])

    return aqi_card, temp_card, hum_card, fig, title, badge, summary, breakdown


def _score_bar(label, val, weight, color):
    pct = round(val * 100, 1)
    return html.Div([
        html.Div([
            html.Span(label, style={"fontSize":"0.78rem","color":"#8b9bb4","width":"66px","display":"inline-block"}),
            html.Span(f"×{weight}", style={"fontSize":"0.7rem","color":"#4a5a74","marginRight":"8px"}),
        ], style={"display":"flex","alignItems":"center"}),
        html.Div([
            html.Div(style={
                "width":f"{pct}%","height":"6px","borderRadius":"3px",
                "background":color,"transition":"width 0.6s ease",
                "minWidth": "4px"
            }),
        ], style={"flex":"1","background":"rgba(255,255,255,0.06)","borderRadius":"3px","overflow":"hidden"}),
        html.Span(f"{pct}%", style={"fontSize":"0.75rem","color":"#8b9bb4","width":"38px","textAlign":"right"}),
    ], style={"display":"flex","alignItems":"center","gap":"10px","marginBottom":"8px"})
