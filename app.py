import dash
from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc

from calculo_interactivo.config import NEGRO, AMARILLO, GRIS_SUAVE
from calculo_interactivo.components.sidebar import crear_sidebar
from calculo_interactivo.layouts.derivadas import crear_layout_derivadas
from calculo_interactivo.layouts.integrales import crear_layout_integrales
from calculo_interactivo.layouts.teoria import crear_layout_teoria
from calculo_interactivo.layouts.inicio import crear_layout_inicio
from calculo_interactivo.layouts.limites import crear_layout_limites  
from calculo_interactivo.callbacks.derivadas_cb import registrar_callbacks_derivadas
from calculo_interactivo.callbacks.integrales_cb import registrar_callbacks_integrales
from calculo_interactivo.callbacks.limites_cb import registrar_callbacks_limites
from calculo_interactivo.callbacks.teclado_cb import registrar_callbacks_teclado 

app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.DARKLY],
    title="Cálculo Interactivo",
    suppress_callback_exceptions=True
)

app.layout = html.Div(
    [
        dcc.Location(id="url"),
        crear_sidebar(),
        html.Div(id="contenido-pagina")
    ],
    style={"backgroundColor": NEGRO, "minHeight": "100vh", "fontFamily": "Segoe UI, sans-serif"},
)

@app.callback(
    Output("contenido-pagina", "children"),
    Input("url", "pathname")
)
def renderizar_pagina(pathname):
    if pathname == "/integrales":
        return crear_layout_integrales()
    elif pathname == "/derivadas":
        return crear_layout_derivadas()
    elif pathname == "/teoria":
        return crear_layout_teoria()
    elif pathname == "/limites":
        return crear_layout_limites()  
    else:
        return crear_layout_inicio()

registrar_callbacks_derivadas(app)
registrar_callbacks_integrales(app)
registrar_callbacks_limites(app)
registrar_callbacks_teclado(app)  

if __name__ == "__main__":
    app.run(debug=True)