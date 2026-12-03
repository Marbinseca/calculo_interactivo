from dash import html, dcc
import dash_bootstrap_components as dbc
from calculo_interactivo.config import (
    GRIS_OSCURO, GRIS_MEDIO, GRIS_TEXTO, GRIS_SUAVE, AMARILLO
)

def crear_layout_teoria():
    return html.Div(
        [
            html.H1("Teoría del Cálculo", style={"color": AMARILLO, "fontWeight": "700"}),
            html.P("Repasa los conceptos fundamentales y las reglas antes de practicar.",
                   style={"color": GRIS_SUAVE, "maxWidth": "720px"}),
            html.Hr(style={"borderColor": GRIS_MEDIO}),
            
            dbc.Accordion(
                [
                    # Acordeón 1: Límites
                    dbc.AccordionItem(
                        [
                            html.P("El límite de una función f(x) cuando x se acerca a un valor c es el valor al que se aproxima la función. Es la base del cálculo.", style={"color": GRIS_TEXTO}),
                            html.Div([
                                dcc.Markdown(
                                    "$$\\lim_{x \\to c} f(x) = L$$", 
                                    mathjax=True, 
                                    style={"color": AMARILLO, "textAlign": "center", "fontSize": "1.2rem"}
                                )
                            ], style={"backgroundColor": "#111", "padding": "15px", "borderRadius": "5px", "marginTop": "10px"})
                        ],
                        title="1. Introducción a los Límites",
                        style={"backgroundColor": GRIS_OSCURO, "color": GRIS_TEXTO, "border": f"1px solid {GRIS_MEDIO}"}
                    ),
                    
                    # Acordeón 2: Derivadas (Definición)
                    dbc.AccordionItem(
                        [
                            html.P("La derivada mide la tasa de cambio instantánea de una función. Geométricamente, es la pendiente de la recta tangente en un punto.", style={"color": GRIS_TEXTO}),
                            html.Div([
                                dcc.Markdown(
                                    "$$f'(x) = \\lim_{h \\to 0} \\frac{f(x+h) - f(x)}{h}$$", 
                                    mathjax=True, 
                                    style={"color": AMARILLO, "textAlign": "center", "fontSize": "1.2rem"}
                                )
                            ], style={"backgroundColor": "#111", "padding": "15px", "borderRadius": "5px", "marginTop": "10px"})
                        ],
                        title="2. ¿Qué es una Derivada? (Definición)",
                        style={"backgroundColor": GRIS_OSCURO, "color": GRIS_TEXTO, "border": f"1px solid {GRIS_MEDIO}"}
                    ),

                    # Acordeón 3: Reglas de Derivación
                    dbc.AccordionItem(
                        [
                            html.P("Estas son las reglas más importantes que usarás en el módulo de derivadas:", style={"color": GRIS_TEXTO}),
                            html.Ul([
                                html.Li([
                                    html.Span("Potencia: "),
                                    dcc.Markdown("$$\\frac{d}{dx}(x^n) = n x^{n-1}$$", mathjax=True, style={"display": "inline-block", "margin": "0", "color": AMARILLO})
                                ], className="mb-3"),
                                html.Li([
                                    html.Span("Constante: "),
                                    dcc.Markdown("$$\\frac{d}{dx}(c) = 0$$", mathjax=True, style={"display": "inline-block", "margin": "0", "color": AMARILLO})
                                ], className="mb-3"),
                                html.Li([
                                    html.Span("Suma/Resta: "),
                                    dcc.Markdown("$$\\frac{d}{dx}(f \\pm g) = f' \\pm g'$$", mathjax=True, style={"display": "inline-block", "margin": "0", "color": AMARILLO})
                                ], className="mb-3"),
                                html.Li([
                                    html.Span("Producto: "),
                                    dcc.Markdown("$$\\frac{d}{dx}(f \\cdot g) = f'g + fg'$$", mathjax=True, style={"display": "inline-block", "margin": "0", "color": AMARILLO})
                                ], className="mb-3"),
                                html.Li([
                                    html.Span("Cadena: "),
                                    dcc.Markdown("$$\\frac{d}{dx}(f(g(x))) = f'(g(x)) \\cdot g'(x)$$", mathjax=True, style={"display": "inline-block", "margin": "0", "color": AMARILLO})
                                ], className="mb-3"),
                                html.Li([
                                    html.Span("Seno y Coseno: "),
                                    dcc.Markdown("$$\\frac{d}{dx}(\\sin x) = \\cos x, \\quad \\frac{d}{dx}(\\cos x) = -\\sin x$$", mathjax=True, style={"display": "inline-block", "margin": "0", "color": AMARILLO})
                                ], className="mb-3"),
                            ])
                        ],
                        title="3. Reglas de Derivación",
                        style={"backgroundColor": GRIS_OSCURO, "color": GRIS_TEXTO, "border": f"1px solid {GRIS_MEDIO}"}
                    ),

                    # Acordeón 4: Integrales
                    dbc.AccordionItem(
                        [
                            html.P("La integral es el proceso inverso a la derivada. La integral definida calcula el área bajo la curva entre dos puntos a y b.", style={"color": GRIS_TEXTO}),
                            html.Div([
                                dcc.Markdown(
                                    "$$\\int_{a}^{b} f(x) dx = F(b) - F(a)$$", 
                                    mathjax=True, 
                                    style={"color": AMARILLO, "textAlign": "center", "fontSize": "1.2rem"}
                                )
                            ], style={"backgroundColor": "#111", "padding": "15px", "borderRadius": "5px", "marginBottom": "15px"}),
                            
                            html.P("Reglas básicas de integración:", style={"color": GRIS_TEXTO}),
                            html.Ul([
                                html.Li([
                                    html.Span("Potencia: "),
                                    dcc.Markdown("$$\\int x^n dx = \\frac{x^{n+1}}{n+1} + C$$", mathjax=True, style={"display": "inline-block", "margin": "0", "color": AMARILLO})
                                ], className="mb-3"),
                                html.Li([
                                    html.Span("Constante: "),
                                    dcc.Markdown("$$\\int k dx = kx + C$$", mathjax=True, style={"display": "inline-block", "margin": "0", "color": AMARILLO})
                                ], className="mb-3"),
                                html.Li([
                                    html.Span("Seno: "),
                                    dcc.Markdown("$$\\int \\sin x dx = -\\cos x + C$$", mathjax=True, style={"display": "inline-block", "margin": "0", "color": AMARILLO})
                                ], className="mb-3"),
                                html.Li([
                                    html.Span("Coseno: "),
                                    dcc.Markdown("$$\\int \\cos x dx = \\sin x + C$$", mathjax=True, style={"display": "inline-block", "margin": "0", "color": AMARILLO})
                                ], className="mb-3"),
                            ])
                        ],
                        title="4. Integrales y Área Bajo la Curva",
                        style={"backgroundColor": GRIS_OSCURO, "color": GRIS_TEXTO, "border": f"1px solid {GRIS_MEDIO}"}
                    ),
                ],
                start_collapsed=True,
                flush=True,
                style={"backgroundColor": "transparent"}
            )
        ],
        style={"marginLeft": "17rem", "padding": "2.5rem 2rem", "minHeight": "100vh", "maxWidth": "900px"},
    )