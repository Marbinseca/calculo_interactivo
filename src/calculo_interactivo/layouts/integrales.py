from dash import html, dcc
import dash_bootstrap_components as dbc
from calculo_interactivo.config import (
    GRIS_OSCURO, GRIS_MEDIO, GRIS_TEXTO, GRIS_SUAVE, AMARILLO, NARANJA, NEGRO
)
from calculo_interactivo.components.teclado import crear_teclado

def crear_layout_integrales():
    return html.Div(
        [
            dcc.Store(id="store-funcion-integral"),
            html.H1("Módulo de Integrales", style={"color": AMARILLO, "fontWeight": "700"}),
            html.P("Ingresa una función y ajusta los límites para ver el área bajo la curva.",
                   style={"color": GRIS_SUAVE, "maxWidth": "720px"}),
            html.Hr(style={"borderColor": GRIS_MEDIO}),
            
            # --- ZONA DE ENTRADA ---
            dbc.Row(
                [
                    # Columna Izquierda: Input y Teclado
                    dbc.Col(
                        [
                            dbc.Input(
                                id={"type": "input-funcion", "module": "integrales"}, 
                                placeholder="Ej: x**2 + sin(x)", 
                                type="text", value="x**3 - 2*x",
                                style={"backgroundColor": GRIS_MEDIO, "color": AMARILLO, "border": f"1px solid {GRIS_SUAVE}", "marginBottom": "10px"}
                            ),
                            crear_teclado("integrales")
                        ],
                        width=7
                    ),
                    # Columna Derecha: Botones Apilados
                    dbc.Col(
                        [
                            dbc.Button("Integrar", id="btn-integrar", color="warning", className="w-100 mb-3", 
                                       style={"color": NEGRO, "fontWeight": "bold", "padding": "12px"}),
                            dbc.Button("Limpiar", id="btn-limpiar-integral", color="danger", className="w-100", 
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
                            dcc.Graph(id="grafica-integral", style={"height": "400px"}),
                            html.Div([
                                html.H6("Límite inferior (a)", style={"color": AMARILLO}),
                                dcc.Slider(
                                    id="slider-a", min=-4, max=0, step=0.1, value=-2.0,
                                    marks={i: {"label": str(i), "style": {"color": "#e6e6e6", "fontWeight": "bold"}} for i in range(-4, 1)},
                                    tooltip={"placement": "bottom", "always_visible": False},
                                    updatemode='drag'
                                ),
                                html.H6("Límite superior (b)", style={"color": AMARILLO, "marginTop": "15px"}),
                                dcc.Slider(
                                    id="slider-b", min=0, max=4, step=0.1, value=2.0,
                                    marks={i: {"label": str(i), "style": {"color": "#e6e6e6", "fontWeight": "bold"}} for i in range(0, 5)},
                                    tooltip={"placement": "bottom", "always_visible": False},
                                    updatemode='drag'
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
                                        html.Div(id="cont-integral-f", style={"color": GRIS_TEXTO, "marginTop": "5px"})
                                    ], className="mb-3"),
                                    html.Div([
                                        html.Span("Integral indefinida:", style={"color": NARANJA, "fontSize": "0.9rem", "fontWeight": "bold"}),
                                        html.Div(id="cont-integral-indef", style={"color": AMARILLO, "marginTop": "5px"})
                                    ], className="mb-3"),
                                    html.Div([
                                        html.Span("Integral definida:", style={"color": NARANJA, "fontSize": "0.9rem", "fontWeight": "bold"}),
                                        html.Div(id="cont-integral-def", style={"color": AMARILLO, "marginTop": "5px"})
                                    ], className="mb-3"),
                                    html.Hr(style={"borderColor": GRIS_MEDIO}),
                                    html.H5("Explicación", style={"color": NARANJA, "fontWeight": "bold"}),
                                    html.Div(id="texto-integral", style={"color": GRIS_TEXTO}),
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