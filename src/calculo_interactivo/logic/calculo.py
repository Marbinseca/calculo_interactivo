import sympy as sp
import numpy as np

def calcular_derivada(funcion_str):
    """
    Recibe un string con la función, devuelve una tupla (latex_f, latex_df, error).
    """
    try:
        x = sp.Symbol('x')
        f = sp.sympify(funcion_str)
        df = sp.diff(f, x)
        return sp.latex(f), sp.latex(df), None
    except Exception as e:
        return None, None, str(e)

def generar_datos_grafica(funcion_str):
    """
    Genera los arreglos x, y_f, y_df para Plotly.
    """
    try:
        x_sym = sp.Symbol('x')
        f = sp.sympify(funcion_str)
        df = sp.diff(f, x_sym)
        
        # Convertir a funciones evaluables por numpy
        f_num = sp.lambdify(x_sym, f, 'numpy')
        df_num = sp.lambdify(x_sym, df, 'numpy')
        
        # Generar dominio: de -5 a 5
        x_vals = np.linspace(-5, 5, 400)
        
        y_f = f_num(x_vals)
        y_df = df_num(x_vals)
        
        y_f = np.full_like(x_vals, y_f) if np.isscalar(y_f) else y_f
        y_df = np.full_like(x_vals, y_df) if np.isscalar(y_df) else y_df
        
        y_f = np.where(np.abs(y_f) > 1000, np.nan, y_f)
        y_df = np.where(np.abs(y_df) > 1000, np.nan, y_df)
        
        return x_vals, y_f, y_df, f_num, df_num, None
    except Exception as e:
        return None, None, None, None, None, str(e)

def calcular_recta_tangente(f_num, df_num, x0):
    """
    Calcula los valores para dibujar la recta tangente en x0.
    Devuelve y_tangente, pendiente y el punto de contacto.
    """
    try:
        m = float(df_num(x0)) # Pendiente
        y0 = float(f_num(x0)) # Punto de contacto
        
        # Generar la recta tangente: y = m(x - x0) + y0
        # Usamos un rango pequeño alrededor de x0 para que se vea como una recta
        x_tan = np.linspace(x0 - 1.5, x0 + 1.5, 100)
        y_tan = m * (x_tan - x0) + y0
        
        return x_tan, y_tan, m, y0, None
    except Exception as e:
        return None, None, None, None, str(e)