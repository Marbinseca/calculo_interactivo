from dash import html, dcc
import dash_bootstrap_components as dbc
from calculo_interactivo.config import (
    GRIS_OSCURO, GRIS_MEDIO, GRIS_TEXTO, GRIS_SUAVE, AMARILLO, NARANJA, ROJO, NEGRO
)

def crear_layout_inicio():
    return html.Div(
        [
            # --- HERO SECTION (Bienvenida) ---
            html.Div(
                [
                    html.H1("Bienvenido a Cálculo Interactivo", 
                            style={"color": AMARILLO, "fontWeight": "700", "fontSize": "3rem", "marginBottom": "1rem"}),
                    html.P("La herramienta definitiva para visualizar, experimentar y comprender las derivadas e integrales sin memorizar.",
                           style={"color": GRIS_TEXTO, "fontSize": "1.2rem", "maxWidth": "800px", "marginBottom": "2rem"}),
                    html.P("Selecciona un módulo para comenzar a explorar:",
                           style={"color": GRIS_SUAVE, "fontWeight": "bold", "marginBottom": "1.5rem"}),
                ],
                style={"padding": "2rem 0"}
            ),
            
            html.Hr(style={"borderColor": GRIS_MEDIO, "marginBottom": "2rem"}),

            # --- TARJETAS DE MÓDULOS ---
            dbc.Row(
                [
                    # Tarjeta de Derivadas
                    dbc.Col(
                        dcc.Link(
                            dbc.Card(
                                dbc.CardBody([
                                    html.H3("📈 Derivadas", style={"color": NARANJA, "fontWeight": "bold"}),
                                    html.P("Aprende qué es la pendiente de la recta tangente y cómo cambia la función en tiempo real.",
                                           style={"color": GRIS_SUAVE, "fontSize": "0.95rem"}),
                                    html.Div("Explorar derivadas →", style={"color": AMARILLO, "fontWeight": "bold", "marginTop": "1rem"})
                                ]),
                                style={
                                    "backgroundColor": GRIS_OSCURO, 
                                    "border": f"1px solid {GRIS_MEDIO}", 
                                    "height": "100%",
                                    "transition": "transform 0.2s",
                                    "cursor": "pointer"
                                },
                                className="h-100"
                            ),
                            href="/derivadas",
                            style={"textDecoration": "none"}
                        ),
                        width=4, className="mb-4"
                    ),
                    
                    # Tarjeta de Integrales
                    dbc.Col(
                        dcc.Link(
                            dbc.Card(
                                dbc.CardBody([
                                    html.H3("∫ Integrales", style={"color": AMARILLO, "fontWeight": "bold"}),
                                    html.P("Descubre cómo calcular el área bajo la curva y comprende el Teorema Fundamental del Cálculo.",
                                           style={"color": GRIS_SUAVE, "fontSize": "0.95rem"}),
                                    html.Div("Explorar integrales →", style={"color": AMARILLO, "fontWeight": "bold", "marginTop": "1rem"})
                                ]),
                                style={
                                    "backgroundColor": GRIS_OSCURO, 
                                    "border": f"1px solid {GRIS_MEDIO}", 
                                    "height": "100%",
                                    "transition": "transform 0.2s",
                                    "cursor": "pointer"
                                },
                                className="h-100"
                            ),
                            href="/integrales",
                            style={"textDecoration": "none"}
                        ),
                        width=4, className="mb-4"
                    ),

                    # Tarjeta de Teoría
                    dbc.Col(
                        dcc.Link(
                            dbc.Card(
                                dbc.CardBody([
                                    html.H3("📚 Teoría", style={"color": ROJO, "fontWeight": "bold"}),
                                    html.P("Repasa las definiciones, los límites y las reglas de derivación e integración.",
                                           style={"color": GRIS_SUAVE, "fontSize": "0.95rem"}),
                                    html.Div("Leer teoría →", style={"color": AMARILLO, "fontWeight": "bold", "marginTop": "1rem"})
                                ]),
                                style={
                                    "backgroundColor": GRIS_OSCURO, 
                                    "border": f"1px solid {GRIS_MEDIO}", 
                                    "height": "100%",
                                    "transition": "transform 0.2s",
                                    "cursor": "pointer"
                                },
                                className="h-100"
                            ),
                            href="/teoria",
                            style={"textDecoration": "none"}
                        ),
                        width=4, className="mb-4"
                    ),
                ],
                className="g-4"
            ),

            # --- SECCIÓN "¿CÓMO FUNCIONA?" ---
            html.Div(
                [
                    html.H4("¿Cómo funciona?", style={"color": AMARILLO, "marginTop": "2rem", "marginBottom": "1rem"}),
                    dbc.Row(
                        [
                            dbc.Col([
                                html.Div("1️⃣", style={"fontSize": "2rem"}),
                                html.H6("Ingresa una función", style={"color": GRIS_TEXTO}),
                                html.P("Escribe tu función usando sintaxis de Python (ej: x**2 + sin(x)).", style={"color": GRIS_SUAVE, "fontSize": "0.9rem"})
                            ], width=4),
                            dbc.Col([
                                html.Div("2️⃣", style={"fontSize": "2rem"}),
                                html.H6("Visualiza la gráfica", style={"color": GRIS_TEXTO}),
                                html.P("La aplicación calculará la derivada o integral y la dibujará al instante.", style={"color": GRIS_SUAVE, "fontSize": "0.9rem"})
                            ], width=4),
                            dbc.Col([
                                html.Div("3️⃣", style={"fontSize": "2rem"}),
                                html.H6("Experimenta", style={"color": GRIS_TEXTO}),
                                html.P("Mueve los deslizadores para ver cómo cambia la pendiente o el área.", style={"color": GRIS_SUAVE, "fontSize": "0.9rem"})
                            ], width=4),
                        ]
                    )
                ],
                style={"backgroundColor": GRIS_OSCURO, "padding": "20px", "borderRadius": "10px", "border": f"1px solid {GRIS_MEDIO}", "marginTop": "2rem"}
            )
        ],
        style={"marginLeft": "17rem", "padding": "2.5rem 2rem", "minHeight": "100vh", "maxWidth": "1200px"},
    )