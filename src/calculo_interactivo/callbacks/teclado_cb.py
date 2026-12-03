import dash
from dash import Input, Output, State, no_update, ctx

def registrar_callbacks_teclado(app):
    @app.callback(
        Output({"type": "input-funcion", "module": dash.ALL}, "value"),
        Input({"type": "btn-teclado-derivadas", "index": dash.ALL}, "n_clicks"),
        Input({"type": "btn-teclado-integrales", "index": dash.ALL}, "n_clicks"),
        Input({"type": "btn-teclado-limites", "index": dash.ALL}, "n_clicks"),
        State({"type": "input-funcion", "module": dash.ALL}, "value"),
        State({"type": "input-funcion", "module": dash.ALL}, "id"),
        prevent_initial_call=True
    )
    def manejar_teclado_global(n_clicks_der, n_clicks_int, n_clicks_lim, textos, ids):
        boton_id = ctx.triggered_id
        if boton_id is None:
            return [no_update] * len(textos)

        prefijo = boton_id["type"].replace("btn-teclado-", "")
        
        idx_input = None
        for i, id_input in enumerate(ids):
            if id_input["module"] == prefijo:
                idx_input = i
                break

        if idx_input is None:
            return [no_update] * len(textos)

        valor_insertar = boton_id["index"]
        texto_actual = textos[idx_input] or ""

        if valor_insertar == "DEL":
            nuevo_texto = ""
        else:
            nuevo_texto = texto_actual + valor_insertar

        resultados = [no_update] * len(textos)
        resultados[idx_input] = nuevo_texto
        return resultados