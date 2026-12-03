from dash import html, dcc
import dash_bootstrap_components as dbc
from calculo_interactivo.config import (
    GRIS_OSCURO, GRIS_MEDIO, GRIS_TEXTO, GRIS_SUAVE, AMARILLO, NARANJA, NEGRO
)
from calculo_interactivo.components.teclado import crear_teclado

def crear_layout_limites():
    return html.Div(
        [
            dcc.Store(id="store-funcion-limite"),
            
            html.H1("Módulo de Límites", style={"color": AMARILLO, "fontWeight": "700"}),
            html.P("Analiza el comportamiento de una función cuando se acerca a un punto c.",
                   style={"color": GRIS_SUAVE, "maxWidth": "720px"}),
            html.Hr(style={"borderColor": GRIS_MEDIO}),
            
            # --- ZONA DE ENTRADA ---
            dbc.Row(
                [
                    # Columna Izquierda: Input y Teclado
                    dbc.Col(
                        [
                            dbc.Input(
                                id={"type": "input-funcion", "module": "limites"}, 
                                placeholder="Ej: sin(x)/x", 
                                type="text", value="sin(x)/x",
                                style={"backgroundColor": GRIS_MEDIO, "color": AMARILLO, "border": f"1px solid {GRIS_SUAVE}", "marginBottom": "10px"}
                            ),
                            crear_teclado("limites")
                        ],
                        width=7
                    ),
                    # Columna Derecha: Botones Apilados
                    dbc.Col(
                        [
                            dbc.Button("Analizar Límite", id="btn-limite", color="warning", className="w-100 mb-3", 
                                       style={"color": NEGRO, "fontWeight": "bold", "padding": "12px"}),
                            dbc.Button("Limpiar", id="btn-limpiar-limite", color="danger", className="w-100", 
                                       style={"color": "#ffffff", "fontWeight": "bold", "padding": "12px"})
                        ],
                        width=5,
                        style={"display": "flex", "flexDirection": "column", "justifyContent": "flex-start"}
                    ),
                ],
                className="mb-4",
            ),

            # --- ZONA DE RESULTADOS Y GRÁFICA ---
            dbc.Row(
                [
                    dbc.Col(
                        [
                            dcc.Graph(id="grafica-limite", style={"height": "400px"}),
                            html.Div([
                                html.Div([
                                    html.H6("Punto de análisis (c)", style={"color": AMARILLO, "display": "inline-block"}),
                                    html.Span(id="texto-c", style={"color": NARANJA, "fontWeight": "bold", "float": "right"})
                                ], style={"overflow": "hidden"}),
                                dcc.Slider(
                                    id="slider-c", min=-4, max=4, step=1, value=0,
                                    marks={i: {"label": str(i), "style": {"color": "#e6e6e6", "fontWeight": "bold"}} for i in range(-4, 5)},
                                    tooltip={"placement": "bottom", "always_visible": False},
                                ),
                                html.H6("Cercanía (δ)", style={"color": AMARILLO, "marginTop": "15px"}),
                                dcc.Slider(
                                    id="slider-delta", min=0.1, max=2.0, step=0.1, value=1.0,
                                    marks={i/10: {"label": f"{i/10:.1f}", "style": {"color": "#e6e6e6", "fontWeight": "bold"}} for i in range(1, 21, 4)},
                                    tooltip={"placement": "bottom", "always_visible": False},
                                )
                            ], style={"backgroundColor": GRIS_OSCURO, "padding": "15px", "borderRadius": "5px", "border": f"1px solid {GRIS_MEDIO}", "marginTop": "15px"})
                        ],
                        width=7
                    ),
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                [
                                    html.H5("Resultado simbólico", style={"color": AMARILLO, "fontWeight": "bold"}),
                                    html.Div([
                                        html.Span("Función original:", style={"color": GRIS_SUAVE, "fontSize": "0.9rem"}),
                                        html.Div(id="cont-limite-f", style={"color": GRIS_TEXTO, "marginTop": "5px"})
                                    ], className="mb-3"),
                                    html.Div([
                                        html.Span("Límite:", style={"color": NARANJA, "fontSize": "0.9rem", "fontWeight": "bold"}),
                                        html.Div(id="cont-limite-res", style={"color": AMARILLO, "marginTop": "5px"})
                                    ], className="mb-3"),
                                    html.Hr(style={"borderColor": GRIS_MEDIO}),
                                    html.H5("Tabla de aproximación", style={"color": NARANJA, "fontWeight": "bold"}),
                                    html.Div(id="tabla-limite", style={"color": GRIS_TEXTO, "fontSize": "0.85rem"}),
                                ]
                            ),
                            style={"backgroundColor": GRIS_OSCURO, "border": f"1px solid {GRIS_MEDIO}", "height": "100%"}
                        ),
                        width=5
                    ),
                ],
                className="g-4"
            ),
        ],
        style={"marginLeft": "17rem", "padding": "2.5rem 2rem", "minHeight": "100vh"},
    )