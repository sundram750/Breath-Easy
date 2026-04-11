"""BreathEasy — Main Dash Application Entry Point"""
import dash
import dash_bootstrap_components as dbc
from dash import html, dcc

app = dash.Dash(
    __name__,
    use_pages=True,
    external_stylesheets=[
        dbc.themes.BOOTSTRAP,
        "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap",
    ],
    suppress_callback_exceptions=True,
    title="BreathEasy — Asthma Risk Dashboard",
    meta_tags=[
        {"name": "viewport", "content": "width=device-width, initial-scale=1"},
        {"name": "description", "content": "Real-Time Asthma Risk Intelligence for India's Smart Cities"},
    ],
)

# ── Navbar ─────────────────────────────────────────────────────────────────
navbar = dbc.Navbar(
    dbc.Container(
        [
            dcc.Link(
                dbc.Row(
                    [
                        dbc.Col(html.Span("🫁", className="navbar-logo")),
                        dbc.Col(dbc.NavbarBrand("BreathEasy", className="navbar-brand-text")),
                    ],
                    align="center",
                    className="g-0",
                ),
                href="/",
                style={"textDecoration": "none"},
            ),
            dbc.NavbarToggler(id="navbar-toggler", n_clicks=0),
            dbc.Collapse(
                dbc.Nav(
                    [
                        dbc.NavItem(dbc.NavLink("🏠 Home",          href="/",        active="exact")),
                        dbc.NavItem(dbc.NavLink("👤 My Dashboard",  href="/patient", active="exact")),
                        dbc.NavItem(dbc.NavLink("🏙️ City View",    href="/city",    active="exact")),
                        dbc.NavItem(dbc.NavLink("📈 Trends",        href="/trends",  active="exact")),
                        dbc.NavItem(html.Span("● Demo Mode", className="demo-badge")),
                    ],
                    navbar=True,
                    className="ms-auto",
                ),
                id="navbar-collapse",
                navbar=True,
                is_open=False,
            ),
        ],
        fluid=True,
    ),
    className="breatheasy-navbar",
    sticky="top",
)


@app.callback(
    dash.Output("navbar-collapse", "is_open"),
    dash.Input("navbar-toggler", "n_clicks"),
    dash.State("navbar-collapse", "is_open"),
)
def toggle_navbar(n, is_open):
    if n:
        return not is_open
    return is_open


# ── Root Layout ─────────────────────────────────────────────────────────────
app.layout = html.Div(
    [navbar, dash.page_container],
    className="app-wrapper",
)

if __name__ == "__main__":
    import sys, io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    print("BreathEasy starting at http://127.0.0.1:8050")
    app.run(debug=True, host="127.0.0.1", port=8050)
