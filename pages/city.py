"""BreathEasy — City-Wide Comparison Dashboard"""
import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
from data.mock_data   import CITY_DATA, aqi_label
from data.risk_engine import calculate_risk
from config import CITIES

dash.register_page(__name__, path="/city", name="City View", title="BreathEasy — City Comparison")


# ── Compute all-city data ────────────────────────────────────────────────────

def compute_all_cities():
    rows = []
    for city in CITIES:
        d = CITY_DATA[city]
        r = calculate_risk(d["pm25"], d["pm10"], d["no2"], d["o3"], d["pollen"], d["temp"], d["humidity"])
        al, ac = aqi_label(d["aqi"])
        rows.append({
            "city":        city,
            "state":       d["state"],
            "aqi":         d["aqi"],
            "aqi_label":   al,
            "aqi_color":   ac,
            "temp":        d["temp"],
            "humidity":    d["humidity"],
            "risk_score":  r["score_pct"],
            "tier":        r["tier"],
            "tier_label":  r["tier_label"],
            "tier_color":  r["tier_color"],
            "tier_emoji":  r["tier_emoji"],
        })
    rows.sort(key=lambda x: x["risk_score"], reverse=True)
    return rows


ALL = compute_all_cities()


# ── Comparison Bar Chart ─────────────────────────────────────────────────────

def make_comparison_chart(rows):
    cities = [r["city"]       for r in rows]
    scores = [r["risk_score"] for r in rows]
    colors = [r["tier_color"] for r in rows]
    aqis   = [r["aqi"]        for r in rows]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=cities, x=scores,
        orientation="h",
        marker=dict(color=colors, opacity=0.85, line=dict(color="rgba(255,255,255,0.1)", width=1)),
        text=[f"Score {s:.1f}% | AQI {a}" for s, a in zip(scores, aqis)],
        textposition="outside",
        textfont=dict(color="#8b9bb4", size=11),
        hovertemplate="<b>%{y}</b><br>Risk Score: %{x:.1f}%<extra></extra>",
    ))

    # Tier band lines
    for x_val, lbl, clr in [(30,"Moderate","rgba(255,187,51,.5)"),(55,"High","rgba(255,107,53,.5)"),(75,"Critical","rgba(229,57,53,.5)")]:
        fig.add_vline(x=x_val, line_dash="dot", line_color=clr, line_width=1.5,
                      annotation_text=lbl, annotation_font_color=clr,
                      annotation_position="top", annotation_font_size=10)

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=80, t=20, b=10), height=320,
        font={"color":"#e8edf8","family":"Inter"},
        xaxis=dict(range=[0,110], showgrid=True, gridcolor="rgba(255,255,255,0.05)",
                   ticksuffix="%", color="#4a5a74"),
        yaxis=dict(showgrid=False, color="#e8edf8", tickfont=dict(size=13)),
        showlegend=False,
        bargap=0.3,
    )
    return fig


def city_card(row):
    return html.Div([
        html.Div(row["tier_emoji"], style={"fontSize":"1.6rem","marginBottom":"4px"}),
        html.Div(row["city"],  className="city-name"),
        html.Div(row["state"], className="city-state"),
        html.Div(str(row["aqi"]), className="city-aqi-val", style={"color": row["aqi_color"]}),
        html.Div(f"AQI · {row['aqi_label']}", className="city-meta"),
        html.Div([
            html.Span(f"{row['tier_emoji']} {row['tier_label']}",
                      className=f"risk-badge risk-{row['tier']}", style={"fontSize":"0.72rem","padding":"4px 12px"}),
        ], style={"marginTop":"10px"}),
        html.Div(f"🌡️ {row['temp']}°C  💧 {row['humidity']}%", className="city-meta", style={"marginTop":"8px"}),
    ], className="city-card fade-in")


# ── Layout ───────────────────────────────────────────────────────────────────

best  = ALL[-1]
worst = ALL[0]

layout = html.Div([
    dbc.Container([
        html.Div([
            html.H1("🏙️ City Comparison", style={"fontSize":"2rem","fontWeight":"800","marginBottom":"6px"}),
            html.P("Real-time asthma risk across India's major smart cities.", style={"color":"#8b9bb4"}),
        ], className="page-header"),

        # Worst & Best
        dbc.Row([
            dbc.Col([
                html.Div([
                    html.P("⚠️ Highest Risk Today", style={"fontSize":"0.75rem","color":"#8b9bb4","textTransform":"uppercase","letterSpacing":".5px","marginBottom":"6px"}),
                    html.Div(f"🏙️ {worst['city']}", style={"fontSize":"1.5rem","fontWeight":"800"}),
                    html.Div(f"AQI {worst['aqi']} · {worst['tier_label']}", style={"color": worst["tier_color"],"marginTop":"4px"}),
                    html.Div(f"Risk Score: {worst['risk_score']:.1f}%", style={"color":"#8b9bb4","fontSize":"0.85rem","marginTop":"4px"}),
                ], className="glass-card"),
            ], md=6),
            dbc.Col([
                html.Div([
                    html.P("✅ Cleanest Air Today", style={"fontSize":"0.75rem","color":"#8b9bb4","textTransform":"uppercase","letterSpacing":".5px","marginBottom":"6px"}),
                    html.Div(f"🏙️ {best['city']}", style={"fontSize":"1.5rem","fontWeight":"800"}),
                    html.Div(f"AQI {best['aqi']} · {best['tier_label']}", style={"color": best["tier_color"],"marginTop":"4px"}),
                    html.Div(f"Risk Score: {best['risk_score']:.1f}%", style={"color":"#8b9bb4","fontSize":"0.85rem","marginTop":"4px"}),
                ], className="glass-card"),
            ], md=6),
        ], className="g-3 mb-4"),

        # Bar chart
        html.P("Risk Score Comparison", className="section-header"),
        html.Div([
            dcc.Graph(figure=make_comparison_chart(ALL), config={"displayModeBar":False}),
        ], className="chart-container mb-4"),

        # City cards grid
        html.P("City Cards", className="section-header"),
        dbc.Row([
            dbc.Col(city_card(row), xs=12, sm=6, md=4, lg=3, className="mb-3")
            for row in ALL
        ], className="g-3"),

        # AQI Breakdown table
        html.P("Detailed Breakdown", className="section-header mt-4"),
        html.Div([
            html.Table([
                html.Thead(html.Tr([
                    html.Th(c, style={"color":"#8b9bb4","fontSize":"0.78rem","textTransform":"uppercase","letterSpacing":".5px","padding":"10px 16px","fontWeight":"600"})
                    for c in ["City", "AQI", "AQI Level", "Temp", "Humidity", "Risk Score", "Risk Tier"]
                ])),
                html.Tbody([
                    html.Tr([
                        html.Td(r["city"],   style={"fontWeight":"600","padding":"10px 16px"}),
                        html.Td(r["aqi"],    style={"color": r["aqi_color"],"fontWeight":"700","padding":"10px 16px"}),
                        html.Td(r["aqi_label"], style={"color":"#8b9bb4","padding":"10px 16px","fontSize":"0.85rem"}),
                        html.Td(f"{r['temp']}°C",    style={"padding":"10px 16px"}),
                        html.Td(f"{r['humidity']}%", style={"padding":"10px 16px"}),
                        html.Td(f"{r['risk_score']:.1f}%", style={"fontWeight":"700","padding":"10px 16px"}),
                        html.Td(html.Span(f"{r['tier_emoji']} {r['tier_label']}", className=f"risk-badge risk-{r['tier']}", style={"fontSize":"0.72rem"}), style={"padding":"10px 16px"}),
                    ], style={"borderBottom":"1px solid rgba(255,255,255,0.05)"})
                    for r in ALL
                ]),
            ], style={"width":"100%","borderCollapse":"collapse"}),
        ], className="glass-card", style={"overflowX":"auto","padding":"0"}),

    ], fluid=False),
], className="page-body")
