from dash import html, dcc, Input, Output, State, no_update
import plotly.graph_objects as go
import numpy as np
from calculo_interactivo.config import ROJO, NARANJA, AMARILLO, GRIS_OSCURO, GRIS_TEXTO, GRIS_MEDIO
from calculo_interactivo.logic.limites import calcular_limite, generar_datos_tabla

VERDE = "#2ca02c"

def registrar_callbacks_limites(app):
    @app.callback(
        Output("cont-limite-f", "children"),
        Output("cont-limite-res", "children"),
        Output("grafica-limite", "figure"),
        Output("tabla-limite", "children"),
        Output("texto-c", "children"),
        Output("store-funcion-limite", "data"),
        Input("btn-limite", "n_clicks"),
        Input("slider-c", "value"),
        Input("slider-delta", "value"),
        State({"type": "input-funcion", "module": "limites"}, "value"), # <-- ID dinámico
        prevent_initial_call=True
    )
    def procesar_limite(n_clicks, c, delta, funcion_str):
        if not funcion_str:
            return html.Div("Por favor, ingresa una función.", style={"color": ROJO}), "", go.Figure(), "", "", ""
        
        latex_f, latex_lim, error = calcular_limite(funcion_str, c)
        if error:
            return html.Div(f"Error: {error}", style={"color": ROJO}), "", go.Figure(), "", "", ""
        
        espacio = " " * ((n_clicks or 0) % 2)
        comp_f = dcc.Markdown(f"$$f(x) = {latex_f}$${espacio}", mathjax=True)
        comp_lim = dcc.Markdown(f"$$\\lim_{{x \\to {c}}} f(x) = {latex_lim}$${espacio}", mathjax=True)
        
        x_izq, y_izq, x_der, y_der, f_num, error_tabla = generar_datos_tabla(funcion_str, c, delta)
        fig = go.Figure()
        if not error_tabla:
            x_vals = np.linspace(c - 2, c + 2, 300)
            y_vals = f_num(x_vals)
            y_vals = np.full_like(x_vals, y_vals) if np.isscalar(y_vals) else y_vals
            y_vals = np.where(np.abs(y_vals) > 100, np.nan, y_vals)
            
            fig.add_trace(go.Scatter(x=x_vals, y=y_vals, name="f(x)", line=dict(color=NARANJA, width=3)))
            fig.add_trace(go.Scatter(x=[c], y=[0], mode="markers", name="c", marker=dict(size=10, color="red", symbol="x")))
            fig.add_trace(go.Scatter(x=x_izq, y=y_izq, mode="markers", name="Aprox. izquierda", marker=dict(size=8, color=AMARILLO, symbol="circle-open")))
            fig.add_trace(go.Scatter(x=x_der, y=y_der, mode="markers", name="Aprox. derecha", marker=dict(size=8, color=VERDE, symbol="circle-open")))
            
            fig.update_layout(
                template="plotly_dark", plot_bgcolor=GRIS_OSCURO, paper_bgcolor=GRIS_OSCURO,
                font=dict(color=GRIS_TEXTO), margin=dict(l=20, r=20, t=40, b=20),
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
        
        tabla = html.Table([
            html.Thead(html.Tr([
                html.Th("Izquierda (x < c)", style={"color": AMARILLO}),
                html.Th("f(x)", style={"color": AMARILLO}),
                html.Th("Derecha (x > c)", style={"color": AMARILLO}),
                html.Th("f(x)", style={"color": AMARILLO}),
            ])),
            html.Tbody([
                html.Tr([
                    html.Td(f"{x_izq[i]:.4f}"), html.Td(f"{y_izq[i]:.4f}"),
                    html.Td(f"{x_der[i]:.4f}"), html.Td(f"{y_der[i]:.4f}"),
                ]) for i in range(len(x_izq))
            ])
        ], style={"width": "100%", "textAlign": "center", "border": f"1px solid {GRIS_MEDIO}"})
        
        return comp_f, comp_lim, fig, tabla, f"c = {c}", funcion_str

    @app.callback(
        Output("cont-limite-f", "children", allow_duplicate=True),
        Output("cont-limite-res", "children", allow_duplicate=True),
        Output("grafica-limite", "figure", allow_duplicate=True),
        Output("tabla-limite", "children", allow_duplicate=True),
        Output("store-funcion-limite", "data", allow_duplicate=True),
        Output("btn-limpiar-limite", "n_clicks"), # <-- Truco
        Input("btn-limpiar-limite", "n_clicks"),
        prevent_initial_call=True
    )
    def limpiar_limite(n_clicks):
        if not n_clicks: return no_update, no_update, no_update, no_update, no_update, no_update
        return "", "", go.Figure(), "", "", 0