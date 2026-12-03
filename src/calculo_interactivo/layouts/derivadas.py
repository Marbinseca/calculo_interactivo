from dash import html, dcc
import dash_bootstrap_components as dbc
from calculo_interactivo.config import (
    GRIS_OSCURO, GRIS_MEDIO, GRIS_TEXTO, GRIS_SUAVE, AMARILLO, NARANJA, NEGRO
)

def crear_layout_derivadas():
    return html.Div(
        [
            # Componente invisible para guardar la función en memoria
            dcc.Store(id="store-funcion"),
            
            html.H1("Módulo de Derivadas", style={"color": AMARILLO, "fontWeight": "700"}),
            html.P("Ingresa una función usando la sintaxis de Python (ej: x**3 - 2*x).",
                   style={"color": GRIS_SUAVE, "maxWidth": "720px"}),
            html.Hr(style={"borderColor": GRIS_MEDIO}),
            
            # --- ZONA DE ENTRADA ---
            dbc.Row(
                [
                    dbc.Col(
                        dbc.Input(id="input-funcion", placeholder="Ej: x**2 + sin(x)", 
                                  type="text", value="x**3 - 2*x",
                                  style={"backgroundColor": GRIS_MEDIO, "color": AMARILLO, "border": f"1px solid {GRIS_SUAVE}"}),
                        width=6
                    ),
                    dbc.Col(
                        dbc.Button("Derivar", id="btn-derivar", color="warning", className="w-100", 
                                   style={"color": NEGRO, "fontWeight": "bold"}),
                        width=3
                    ),
                    dbc.Col(
                        dbc.Button("Limpiar", id="btn-limpiar", color="danger", className="w-100", 
                                   style={"color": "#ffffff", "fontWeight": "bold"}),
                        width=3
                    ),
                ],
                className="mb-4",
            ),

            # --- ZONA DE RESULTADOS Y GRÁFICA ---
            dbc.Row(
                [
                    # Columna de la Gráfica (Izquierda)
                    dbc.Col(
                        [
                            dcc.Graph(id="grafica-derivada", style={"height": "400px"}),
                            
                            html.Div([
                                # Título y valor del slider a la misma altura
                                html.Div([
                                    html.H6("Explora la pendiente (Recta Tangente)", style={"color": AMARILLO, "marginTop": "15px", "display": "inline-block"}),
                                    html.Span(id="texto-x0", style={"color": NARANJA, "fontWeight": "bold", "float": "right", "marginTop": "18px", "fontSize": "1.1rem"})
                                ], style={"overflow": "hidden"}),
                                
                                # Slider sin el tooltip y con las marcas en blanco
                                dcc.Slider(
                                    id="slider-x0",
                                    min=-4, max=4, step=0.1, value=1.0,
                                    marks={
                                        i: {"label": str(i), "style": {"color": "#e6e6e6", "fontWeight": "bold"}} 
                                        for i in range(-4, 5)
                                    },
                                    tooltip={"placement": "bottom", "always_visible": False},
                                    updatemode='drag'
                                ),
                                
                                html.Div(id="texto-pendiente", style={"color": GRIS_TEXTO, "marginTop": "10px", "fontWeight": "bold"})
                            ], style={"backgroundColor": GRIS_OSCURO, "padding": "15px", "borderRadius": "5px", "border": f"1px solid {GRIS_MEDIO}"})
                        ],
                        width=7
                    ),
                    
                    # Columna de Resultados (Derecha)
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                [
                                    html.H5("Resultado simbólico", style={"color": AMARILLO, "fontWeight": "bold"}),
                                    
                                    html.Div([
                                        html.Span("Función original:", style={"color": GRIS_SUAVE, "fontSize": "0.9rem"}),
                                        html.Div(id="contenedor-original", style={"color": GRIS_TEXTO, "marginTop": "5px"})
                                    ], className="mb-3"),
                                    
                                    html.Div([
                                        html.Span("Función derivada:", style={"color": NARANJA, "fontSize": "0.9rem", "fontWeight": "bold"}),
                                        html.Div(id="contenedor-derivada", style={"color": AMARILLO, "marginTop": "5px"})
                                    ], className="mb-3"),
                                    
                                    html.Hr(style={"borderColor": GRIS_MEDIO}),
                                    html.H5("Paso a paso", style={"color": NARANJA, "fontWeight": "bold"}),
                                    html.Div(id="resultado-pasos", style={"color": GRIS_TEXTO}),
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