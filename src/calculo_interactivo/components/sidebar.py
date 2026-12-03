from dash import html
import dash_bootstrap_components as dbc
from calculo_interactivo.config import (
    GRIS_OSCURO, GRIS_MEDIO, GRIS_TEXTO, GRIS_SUAVE, AMARILLO
)

def crear_sidebar():
    return html.Div(
        [
            html.H3("Cálculo Interactivo",
                    style={"color": AMARILLO, "fontWeight": "700", "marginBottom": "4px"}),
            html.P("Derivadas e integrales paso a paso",
                   style={"color": GRIS_SUAVE, "fontSize": "0.8rem", "marginBottom": "1.5rem"}),
            html.Hr(style={"borderColor": GRIS_MEDIO}),
            dbc.Nav(
                [
                    # Los href ahora son las rutas de la app
                    dbc.NavLink("🏠  Inicio",       href="/", active="exact", style={"color": GRIS_TEXTO}),
                    dbc.NavLink("📈  Derivadas",    href="/derivadas", active="exact", style={"color": GRIS_TEXTO}),
                    dbc.NavLink("∫   Integrales",  href="/integrales", active="exact", style={"color": GRIS_TEXTO}),
                    dbc.NavLink("➡️  Límites",      href="/limites", active="exact", style={"color": GRIS_TEXTO}),
                    dbc.NavLink("📚  Teoría",       href="/teoria", active="exact", style={"color": GRIS_TEXTO}),
                ],
                vertical=True,
                pills=True,
            ),
        ],
        style={
            "position": "fixed", "top": 0, "left": 0, "bottom": 0,
            "width": "16rem", "padding": "2rem 1rem",
            "backgroundColor": GRIS_OSCURO,
            "borderRight": f"1px solid {GRIS_MEDIO}",
            "overflowY": "auto",
        },
    )