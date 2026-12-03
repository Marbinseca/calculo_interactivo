import sympy as sp
import numpy as np

def calcular_limite(funcion_str, c):
    """
    Calcula el límite simbólico de f(x) cuando x -> c.
    Devuelve (latex_f, latex_limite, error).
    """
    try:
        x = sp.Symbol('x')
        f = sp.sympify(funcion_str)
        # Calculamos el límite de forma simbólica
        limite = sp.limit(f, x, c)
        
        return sp.latex(f), sp.latex(limite), None
    except Exception as e:
        return None, None, str(e)

def generar_datos_tabla(funcion_str, c, delta):
    """
    Genera los datos para la tabla de aproximación.
    Muestra valores por la izquierda (c - delta) y por la derecha (c + delta).
    """
    try:
        x_sym = sp.Symbol('x')
        f = sp.sympify(funcion_str)
        f_num = sp.lambdify(x_sym, f, 'numpy')
        
        # Valores de aproximación
        x_izq = np.array([c - delta, c - delta/2, c - delta/10])
        x_der = np.array([c + delta/10, c + delta/2, c + delta])
        
        # Evaluar la función
        y_izq = f_num(x_izq)
        y_der = f_num(x_der)
        
        # Asegurarnos de que no haya problemas con escalares
        y_izq = np.full_like(x_izq, y_izq) if np.isscalar(y_izq) else y_izq
        y_der = np.full_like(x_der, y_der) if np.isscalar(y_der) else y_der
        
        return x_izq, y_izq, x_der, y_der, f_num, None
    except Exception as e:
        return None, None, None, None, None, str(e)