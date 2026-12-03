import sympy as sp
import numpy as np

def calcular_integral(funcion_str, a, b):
    """
    Calcula la integral definida de a a b y devuelve la expresión simbólica en LaTeX.
    """
    try:
        x = sp.Symbol('x')
        f = sp.sympify(funcion_str)
        # Calcular la integral indefinida
        integral = sp.integrate(f, x)
        # Calcular la integral definida
        valor_definido = sp.integrate(f, (x, a, b))
        
        return sp.latex(f), sp.latex(integral), sp.latex(valor_definido), float(valor_definido), None
    except Exception as e:
        return None, None, None, None, str(e)

def generar_datos_grafica_integral(funcion_str, a, b):
    """
    Genera los datos para graficar la función y el área sombreada.
    """
    try:
        x_sym = sp.Symbol('x')
        f = sp.sympify(funcion_str)
        f_num = sp.lambdify(x_sym, f, 'numpy')
        
        # Rango completo para la gráfica de fondo
        x_vals = np.linspace(-5, 5, 400)
        y_f = f_num(x_vals)
        y_f = np.full_like(x_vals, y_f) if np.isscalar(y_f) else y_f
        y_f = np.where(np.abs(y_f) > 1000, np.nan, y_f)
        
        # Rango específico para el área sombreada (de a a b)
        x_area = np.linspace(a, b, 200)
        y_area = f_num(x_area)
        y_area = np.full_like(x_area, y_area) if np.isscalar(y_area) else y_area
        
        return x_vals, y_f, x_area, y_area, f_num, None
    except Exception as e:
        return None, None, None, None, None, str(e)