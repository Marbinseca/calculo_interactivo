from dash import html, dcc, Input, Output, State, no_update
import plotly.graph_objects as go
from calculo_interactivo.config import ROJO, NARANJA, AMARILLO, GRIS_OSCURO, GRIS_TEXTO
from calculo_interactivo.logic.calculo import (
    calcular_derivada, generar_datos_grafica, calcular_recta_tangente
)

VERDE = "#2ca02c"

def registrar_callbacks_derivadas(app):
    # CALLBACK 1: El botón "Derivar"
    @app.callback(
        Output("contenedor-original", "children"),
        Output("contenedor-derivada", "children"),
        Output("resultado-pasos", "children"),
        Output("grafica-derivada", "figure"),
        Output("store-funcion", "data"),
        Input("btn-derivar", "n_clicks"),
        State({"type": "input-funcion", "module": "derivadas"}, "value"), # <-- ID dinámico
        prevent_initial_call=True
    )
    def procesar_derivada(n_clicks, funcion_str):
        if not funcion_str:
            return html.Div("Por favor, ingresa una función.", style={"color": ROJO}), "", "", go.Figure(), ""
            
        latex_f, latex_df, error = calcular_derivada(funcion_str)
        
        if error:
            return html.Div(f"Error: {error}", style={"color": ROJO, "fontWeight": "bold"}), "", "", go.Figure(), ""
        
        espacio = " " * (n_clicks % 2)
        comp_original = dcc.Markdown(f"$$f(x) = {latex_f}$${espacio}", mathjax=True)
        comp_derivada = dcc.Markdown(f"$$f'(x) = {latex_df}$${espacio}", mathjax=True)
        
        pasos = [
            html.Li([html.Span("Función original: "), dcc.Markdown(f"$${latex_f}$${espacio}", mathjax=True, style={"display": "inline-block", "margin": "0"})], className="mb-2"),
            html.Li([html.Span("Aplicamos reglas de derivación término a término.")], className="mb-2"),
            html.Li([html.Span("Derivada resultante: "), dcc.Markdown(f"$${latex_df}$${espacio}", mathjax=True, style={"display": "inline-block", "margin": "0"})], className="mb-2"),
            html.Li([html.Span("¡Listo! Ahora puedes explorar la recta tangente con el deslizador.")], className="mb-2")
        ]
        
        x_vals, y_f, y_df, f_num, df_num, error_graf = generar_datos_grafica(funcion_str)
        fig = go.Figure()
        
        if not error_graf:
            fig.add_trace(go.Scatter(x=x_vals, y=y_f, name="f(x)", line=dict(color=NARANJA, width=3)))
            fig.add_trace(go.Scatter(x=x_vals, y=y_df, name="f'(x)", line=dict(color=AMARILLO, width=2, dash="dot")))
            fig.update_layout(
                template="plotly_dark", plot_bgcolor=GRIS_OSCURO, paper_bgcolor=GRIS_OSCURO,
                font=dict(color=GRIS_TEXTO), margin=dict(l=20, r=20, t=40, b=20),
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
        
        return comp_original, comp_derivada, pasos, fig, funcion_str

    # CALLBACK 2: El Slider
    @app.callback(
        Output("grafica-derivada", "figure", allow_duplicate=True),
        Output("texto-pendiente", "children"),
        Output("texto-x0", "children"),
        Input("slider-x0", "value"),
        State("store-funcion", "data"),
        prevent_initial_call=True
    )
    def actualizar_tangente(x0, funcion_str):
        if not funcion_str:
            return no_update, "", ""
            
        _, _, _, f_num, df_num, error = generar_datos_grafica(funcion_str)
        if error:
            return no_update, html.Span(f"Error: {error}", style={"color": ROJO}), ""
            
        x_tan, y_tan, m, y0, error_tan = calcular_recta_tangente(f_num, df_num, x0)
        if error_tan:
            return no_update, html.Span(f"Error en tangente: {error_tan}", style={"color": ROJO}), ""
            
        x_vals, y_f, y_df, _, _, _ = generar_datos_grafica(funcion_str)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_vals, y=y_f, name="f(x)", line=dict(color=NARANJA, width=3)))
        fig.add_trace(go.Scatter(x=x_vals, y=y_df, name="f'(x)", line=dict(color=AMARILLO, width=2, dash="dot")))
        fig.add_trace(go.Scatter(x=x_tan, y=y_tan, name="Tangente", line=dict(color=VERDE, width=2)))
        fig.add_trace(go.Scatter(x=[x0], y=[y0], mode="markers", name="Punto x0", marker=dict(size=10, color=VERDE)))
        fig.update_layout(
            template="plotly_dark", plot_bgcolor=GRIS_OSCURO, paper_bgcolor=GRIS_OSCURO,
            font=dict(color=GRIS_TEXTO), margin=dict(l=20, r=20, t=40, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        
        if abs(m) < 0.05:
            explicacion = "La pendiente es casi cero: hay un punto crítico (máximo, mínimo o inflexión)."
        elif m > 0:
            explicacion = "La función es creciente en este punto (pendiente positiva)."
        else:
            explicacion = "La función es decreciente en este punto (pendiente negativa)."
            
        texto = html.Div([
            html.Div(f"En x₀, la función vale {y0:.2f} y la pendiente es {m:.2f}."),
            html.Div(explicacion, style={"color": AMARILLO})
        ])
        return fig, texto, f"x₀ = {x0:.1f}"

    # CALLBACK 3: Limpiar (Solo limpia los resultados, no el input)
    @app.callback(
        Output("contenedor-original", "children", allow_duplicate=True),
        Output("contenedor-derivada", "children", allow_duplicate=True),
        Output("resultado-pasos", "children", allow_duplicate=True),
        Output("grafica-derivada", "figure", allow_duplicate=True),
        Output("texto-pendiente", "children", allow_duplicate=True),
        Output("store-funcion", "data", allow_duplicate=True),
        Output("btn-limpiar", "n_clicks"), # <-- Truco: Limpiamos nuestro propio contador para que vuelva a 0
        Input("btn-limpiar", "n_clicks"),
        State({"type": "input-funcion", "module": "derivadas"}, "value"),
        prevent_initial_call=True
    )
    def limpiar_campos(n_clicks, texto_actual):
        if not n_clicks: return no_update, no_update, no_update, no_update, no_update, no_update, no_update
        # Nota: Ya no vaciamos el input aquí, solo los resultados.
        return "", "", "", go.Figure(), "", "", 0