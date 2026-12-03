from dash import html
import dash_bootstrap_components as dbc
from calculo_interactivo.config import GRIS_MEDIO, GRIS_TEXTO, NARANJA, NEGRO

def crear_teclado(id_prefijo):
    """
    Crea un teclado matemático. 
    El id_prefijo sirve para que los botones no choquen entre módulos.
    """
    
    # Estilo común para los botones
    estilo_btn = {
        "backgroundColor": GRIS_MEDIO,
        "color": GRIS_TEXTO,
        "fontWeight": "bold",
        "margin": "2px",
        "flex": "1",
        "border": "none",
        "borderRadius": "4px",
        "padding": "8px",
        "fontSize": "0.9rem"
    }
    
    # Estilo especial para el botón de borrar
    estilo_btn_borrar = estilo_btn.copy()
    estilo_btn_borrar["backgroundColor"] = NARANJA
    estilo_btn_borrar["color"] = NEGRO
    
    # Definimos los botones: (Texto que se muestra, Texto que se inserta en el input)
    fila1 = [("7", "7"), ("8", "8"), ("9", "9"), ("/", "/"), ("(", "("), (")", ")")]
    fila2 = [("4", "4"), ("5", "5"), ("6", "6"), ("*", "*"), ("x", "x"), ("^", "**")]
    fila3 = [("1", "1"), ("2", "2"), ("3", "3"), ("-", "-"), ("sin", "sin("), ("cos", "cos(")]
    fila4 = [("0", "0"), (".", "."), ("+", "+"), ("tan", "tan("), ("exp", "exp("), ("log", "log(")]
    fila5 = [("√", "sqrt("), ("π", "pi"), ("e", "E"), ("Borrar", "DEL")]

    def crear_fila(botones):
        return html.Div(
            [
                dbc.Button(
                    texto, 
                    id={"type": f"btn-teclado-{id_prefijo}", "index": valor}, 
                    style=estilo_btn_borrar if valor == "DEL" else estilo_btn,
                    n_clicks=0
                ) for texto, valor in botones
            ],
            style={"display": "flex", "width": "100%"}
        )

    return html.Div(
        [
            crear_fila(fila1),
            crear_fila(fila2),
            crear_fila(fila3),
            crear_fila(fila4),
            crear_fila(fila5),
        ],
        style={
            "backgroundColor": "#222", 
            "padding": "10px", 
            "borderRadius": "5px", 
            "border": f"1px solid {GRIS_MEDIO}",
            "marginTop": "10px"
        }
    )