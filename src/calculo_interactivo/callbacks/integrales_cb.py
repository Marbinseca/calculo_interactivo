from dash import html, dcc, Input, Output, State, no_update
import plotly.graph_objects as go
from calculo_interactivo.config import ROJO, NARANJA, AMARILLO, GRIS_OSCURO, GRIS_TEXTO
from calculo_interactivo.logic.integrales import calcular_integral, generar_datos_grafica_integral

VERDE = "#2ca02c"

def registrar_callbacks_integrales(app):
    @app.callback(
        Output("cont-integral-f", "children"),
        Output("cont-integral-indef", "children"),
        Output("cont-integral-def", "children"),
        Output("grafica-integral", "figure"),
        Output("texto-integral", "children"),
        Output("store-funcion-integral", "data"),
        Input("btn-integrar", "n_clicks"),
        Input("slider-a", "value"),
        Input("slider-b", "value"),
        State("input-funcion-integral", "value"),
        prevent_initial_call=True
    )
    def procesar_integral(n_clicks, a, b, funcion_str):
        if not funcion_str:
            return html.Div("Por favor, ingresa una función.", style={"color": ROJO}), "", "", go.Figure(), "", ""
        
        # Si el usuario mueve los sliders y a > b, los ajustamos
        if a >= b:
            a, b = b, a - 0.1

        latex_f, latex_indef, latex_def, valor_def, error = calcular_integral(funcion_str, a, b)
        
        if error:
            return html.Div(f"Error: {error}", style={"color": ROJO}), "", "", go.Figure(), "", ""
        
        espacio = " " * (n_clicks % 2) if n_clicks else " "
        comp_f = dcc.Markdown(f"$$f(x) = {latex_f}$${espacio}", mathjax=True)
        comp_indef = dcc.Markdown(f"$$\\int f(x) dx = {latex_indef} + C$${espacio}", mathjax=True)
        comp_def = dcc.Markdown(f"$$\\int_{{{a:.1f}}}^{{{b:.1f}}} f(x) dx = {latex_def} \\approx {valor_def:.2f}$${espacio}", mathjax=True)
        
        # Gráfica
        x_vals, y_f, x_area, y_area, f_num, error_graf = generar_datos_grafica_integral(funcion_str, a, b)
        fig = go.Figure()
        
        if not error_graf:
            # Curva original
            fig.add_trace(go.Scatter(x=x_vals, y=y_f, name="f(x)", line=dict(color=NARANJA, width=3)))
            
            # Área sombreada
            fig.add_trace(go.Scatter(
                x=x_area, y=y_area, fill='tozeroy', mode='lines',
                name=f"Área ({a:.1f} a {b:.1f})",
                line=dict(color=VERDE, width=1),
                fillcolor='rgba(44, 160, 44, 0.3)'
            ))
            
            fig.update_layout(
                template="plotly_dark",
                plot_bgcolor=GRIS_OSCURO,
                paper_bgcolor=GRIS_OSCURO,
                font=dict(color=GRIS_TEXTO),
                margin=dict(l=20, r=20, t=40, b=20),
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
        
        # Explicación pedagógica
        explicacion = html.Div([
            html.Div(f"El área total entre x = {a:.1f} y x = {b:.1f} es de {valor_def:.2f} unidades cuadradas."),
            html.Div("Si el área queda por debajo del eje X, la integral será negativa.", style={"color": AMARILLO})
        ])
        
        return comp_f, comp_indef, comp_def, fig, explicacion, funcion_str

    # Callback de limpieza
    @app.callback(
        Output("input-funcion-integral", "value"),
        Output("cont-integral-f", "children", allow_duplicate=True),
        Output("cont-integral-indef", "children", allow_duplicate=True),
        Output("cont-integral-def", "children", allow_duplicate=True),
        Output("grafica-integral", "figure", allow_duplicate=True),
        Output("texto-integral", "children", allow_duplicate=True),
        Output("store-funcion-integral", "data", allow_duplicate=True),
        Input("btn-limpiar-integral", "n_clicks"),
        prevent_initial_call=True
    )
    def limpiar_integral(n_clicks):
        return "", "", "", "", go.Figure(), "", ""