"""BreathEasy — Historical Trends Page"""
import dash
from dash import html, dcc, callback, Input, Output
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
from data.mock_data   import get_historical, CITY_DATA
from data.risk_engine import calculate_risk
from config import CITIES

dash.register_page(__name__, path="/trends", name="Historical Trends", title="BreathEasy — Trends")


# ── Chart builders ────────────────────────────────────────────────────────────

def make_trend_chart(df, city):
    fig = go.Figure()

    # AQI area trace
    fig.add_trace(go.Scatter(
        x=df["date"], y=df["aqi"],
        name="AQI", mode="lines",
        line=dict(color="#00c9ff", width=2),
        fill="tozeroy", fillcolor="rgba(0,201,255,0.07)",
        hovertemplate="<b>%{x|%d %b %Y}</b><br>AQI: %{y}<extra></extra>",
    ))

    # 7-day rolling average
    rolling = df["aqi"].rolling(7, min_periods=1).mean()
    fig.add_trace(go.Scatter(
        x=df["date"], y=rolling,
        name="7-Day Avg", mode="lines",
        line=dict(color="#ffbb33", width=2, dash="dot"),
        hovertemplate="<b>%{x|%d %b %Y}</b><br>7-Day Avg: %{y:.0f}<extra></extra>",
    ))

    # Annotate burn season if in view
    burn_dates = df[(df["date"].dt.month == 10) | (df["date"].dt.month == 11)]
    if not burn_dates.empty:
        peak_idx = burn_dates["aqi"].idxmax()
        fig.add_annotation(
            x=burn_dates.loc[peak_idx, "date"],
            y=burn_dates.loc[peak_idx, "aqi"],
            text="🌾 Burn Season Peak",
            showarrow=True, arrowhead=2,
            arrowcolor="#ff6b35", font=dict(color="#ff6b35", size=11),
            bgcolor="rgba(255,107,53,0.15)", bordercolor="#ff6b35",
            borderwidth=1, borderpad=6, arrowwidth=1.5,
        )

    # WHO safe AQI guideline
    fig.add_hline(y=50, line_dash="dash", line_color="rgba(0,200,81,0.4)", line_width=1.5,
                  annotation_text="WHO Safe (50)", annotation_font_color="rgba(0,200,81,0.6)",
                  annotation_position="right", annotation_font_size=10)

    # Tier band tints
    for y0, y1, clr in [(0,50,"rgba(0,200,81,.04)"),(50,100,"rgba(255,187,51,.04)"),
                         (100,200,"rgba(255,107,53,.04)"),(200,500,"rgba(229,57,53,.05)")]:
        fig.add_hrect(y0=y0, y1=y1, fillcolor=clr, line_width=0)

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=40, b=10), height=320,
        font={"color":"#e8edf8","family":"Inter"},
        title=dict(text=f"AQI History — {city} (180 days)", font=dict(size=13, color="#8b9bb4"), x=0),
        xaxis=dict(showgrid=False, color="#4a5a74", tickformat="%d %b"),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.05)", color="#4a5a74"),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#8b9bb4", size=11)),
        hovermode="x unified",
    )
    return fig


def make_risk_trend_chart(df, city):
    risks = [calculate_risk(row.pm25, row.pm10, row.no2, row.o3, row.pollen, row.temp, row.humidity)["score_pct"] for row in df.itertuples()]
    # Optional tier coloring array if we wanted bars instead of lines:
    clrs = [calculate_risk(row.pm25, row.pm10, row.no2, row.o3, row.pollen, row.temp, row.humidity)["tier_color"] for row in df.itertuples()]

    fig = go.Figure()
    fig.add_traces([
        go.Scatter(x=df["date"], y=[30]*len(df), fill="tozeroy", fillcolor="rgba(0,200,81,.06)", line_width=0, showlegend=False, hoverinfo="skip"),
        go.Scatter(x=df["date"], y=[55]*len(df), fill="tonexty", fillcolor="rgba(255,187,51,.06)", line_width=0, showlegend=False, hoverinfo="skip"),
        go.Scatter(x=df["date"], y=[75]*len(df), fill="tonexty", fillcolor="rgba(255,107,53,.06)", line_width=0, showlegend=False, hoverinfo="skip"),
        go.Scatter(x=df["date"], y=[100]*len(df),fill="tonexty", fillcolor="rgba(229,57,53,.06)",  line_width=0, showlegend=False, hoverinfo="skip"),
    ])
    fig.add_trace(go.Scatter(
        x=df["date"], y=risks, name="Daily Risk %", mode="lines",
        line=dict(color="rgba(255,255,255,0.2)", width=1),
        hovertemplate="<b>%{x|%d %b}</b><br>Risk: %{y:.1f}%<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=df["date"], y=rolling_risk, name="7-Day Avg Risk", mode="lines",
        line=dict(color="#00ff87", width=2.5),
        hovertemplate="<b>%{x|%d %b}</b><br>Avg Risk: %{y:.1f}%<extra></extra>",
    ))

    for y_val, lbl, clr in [(30,"Moderate","rgba(255,187,51,.6)"),(55,"High","rgba(255,107,53,.6)"),(75,"Critical","rgba(229,57,53,.6)")]:
        fig.add_hline(y=y_val, line_dash="dot", line_color=clr, line_width=1,
                      annotation_text=lbl, annotation_font_color=clr,
                      annotation_position="right", annotation_font_size=10)

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=40, b=10), height=260,
        font={"color":"#e8edf8","family":"Inter"},
        title=dict(text=f"Risk Score Trend — {city}", font=dict(size=13, color="#8b9bb4"), x=0),
        xaxis=dict(showgrid=False, color="#4a5a74", tickformat="%d %b"),
        yaxis=dict(range=[0,100], showgrid=True, gridcolor="rgba(255,255,255,0.05)",
                   ticksuffix="%", color="#4a5a74"),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#8b9bb4", size=11)),
        hovermode="x unified",
    )
    return fig


# ── Layout ───────────────────────────────────────────────────────────────────

layout = html.Div([
    dbc.Container([
        html.Div([
            html.H1("📈 Historical Trends", style={"fontSize":"2rem","fontWeight":"800","marginBottom":"6px"}),
            html.P("180-day AQI and risk score history across cities.", style={"color":"#8b9bb4"}),
        ], className="page-header"),

        # City selector
        dbc.Row([
            dbc.Col([
                html.Label("Select City", style={"color":"#8b9bb4","fontSize":"0.78rem","fontWeight":"600","textTransform":"uppercase","letterSpacing":".5px","marginBottom":"6px","display":"block"}),
                dcc.Dropdown(id="trend-city", options=[{"label":c,"value":c} for c in CITIES],
                             value="Delhi", clearable=False),
            ], md=4),
        ], className="mb-4"),

        # Insight cards (computed on load, updated via callback)
        dbc.Row(id="trend-insights", className="g-3 mb-4"),

        # AQI trend chart
        html.Div(id="trend-aqi-chart",  className="chart-container mb-4"),

        # Risk trend chart
        html.Div(id="trend-risk-chart", className="chart-container mb-4"),

        # Context box
        html.Div([
            html.P("📌 Seasonal Patterns", className="section-header", style={"marginBottom":"12px"}),
            html.Div([
                dbc.Row([
                    dbc.Col(html.Div([html.Div("🌾 Oct–Nov", style={"fontWeight":"700","color":"#ff6b35"}), html.Div("Agricultural burning season. AQI spikes 2–3× normal in North India.", style={"fontSize":"0.85rem","color":"#8b9bb4","marginTop":"4px"})], className="glass-card"), md=3),
                    dbc.Col(html.Div([html.Div("❄️ Dec–Jan", style={"fontWeight":"700","color":"#a0b4d0"}), html.Div("Winter thermal inversion traps pollutants close to ground. AQI 2× normal.", style={"fontSize":"0.85rem","color":"#8b9bb4","marginTop":"4px"})], className="glass-card"), md=3),
                    dbc.Col(html.Div([html.Div("🌧️ Jun–Sep", style={"fontWeight":"700","color":"#00c9ff"}), html.Div("Monsoon rains wash out particulates. Lowest AQI of the year in most cities.", style={"fontSize":"0.85rem","color":"#8b9bb4","marginTop":"4px"})], className="glass-card"), md=3),
                    dbc.Col(html.Div([html.Div("☀️ Apr–May", style={"fontWeight":"700","color":"#ffbb33"}), html.Div("Summer dust storms elevate AQI. High temperature adds heat-stress risk.", style={"fontSize":"0.85rem","color":"#8b9bb4","marginTop":"4px"})], className="glass-card"), md=3),
                ], className="g-3"),
            ]),
        ]),
    ], fluid=False),
], className="page-body")


# ── Callback ─────────────────────────────────────────────────────────────────

@callback(
    Output("trend-insights",   "children"),
    Output("trend-aqi-chart",  "children"),
    Output("trend-risk-chart", "children"),
    Input("trend-city", "value"),
)
def update_trends(city):
    df     = get_historical(city, days=180)
    risks  = [calculate_risk(r.pm25, r.pm10, r.no2, r.o3, r.pollen, r.temp, r.humidity)["score_pct"] for r in df.itertuples()]

    avg_aqi  = round(df["aqi"].mean())
    max_aqi  = int(df["aqi"].max())
    avg_risk = round(sum(risks)/len(risks), 1)
    hi_days  = sum(1 for s in risks if s >= 55)

    def ic(label, value, desc, color="#00c9ff"):
        return dbc.Col(html.Div([
            html.Div(label, className="ic-label"),
            html.Div(value, className="ic-value", style={"color": color}),
            html.Div(desc,  className="ic-desc"),
        ], className="insight-card"), xs=6, md=3)

    insights = [
        ic("Avg AQI (180d)", str(avg_aqi), "Average air quality index"),
        ic("Peak AQI",       str(max_aqi), "Worst single-day reading", "#ff6b35"),
        ic("Avg Risk Score", f"{avg_risk}%", "Mean weighted risk score", "#ffbb33"),
        ic("High-Risk Days", str(hi_days),  "Days scored ≥55% risk", "#e53935"),
    ]

    aqi_chart  = dcc.Graph(figure=make_trend_chart(df, city),      config={"displayModeBar": False})
    risk_chart = dcc.Graph(figure=make_risk_trend_chart(df, city), config={"displayModeBar": False})

    return insights, aqi_chart, risk_chart
