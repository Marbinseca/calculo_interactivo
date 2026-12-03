# 📐 Cálculo Interactivo

> **Herramienta web educativa para la enseñanza del cálculo diferencial e integral en bachillerato y media académica.**

[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Dash](https://img.shields.io/badge/Dash-4.5.2-008DE4?logo=plotly&logoColor=white)](https://dash.plotly.com/)
[![SymPy](https://img.shields.io/badge/SymPy-1.14-green?logo=sympy&logoColor=white)](https://www.sympy.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 📖 Descripción del Proyecto

**Cálculo Interactivo** es una aplicación web desarrollada en Python que permite a estudiantes de bachillerato visualizar, experimentar y comprender conceptos fundamentales del cálculo (límites, derivadas e integrales) de forma interactiva.

A diferencia de una calculadora tradicional, esta herramienta no solo muestra el resultado: **explica el proceso, grafica la función y permite manipular variables en tiempo real** para que el estudiante "vea" las matemáticas.

### ✨ Características Principales

- **Módulo de Derivadas**: Calcula derivadas simbólicas (con SymPy) y muestra la gráfica de \( f(x) \) junto con la recta tangente en un punto seleccionable mediante un deslizador.
- **Módulo de Integrales**: Calcula integrales definidas e indefinidas, sombrea el área bajo la curva y actualiza el valor numérico en tiempo real.
- **Módulo de Límites**: Aproxima el valor de una función a un punto \( c \) mediante tablas numéricas y gráficas de aproximación laterales (izquierda/derecha).
- **Módulo de Teoría**: Repaso conceptual con las definiciones y reglas de derivación e integración renderizadas en LaTeX.
- **Visualización Interactiva**: Gráficas dinámicas construidas con Plotly, totalmente responsivas y con tema oscuro.

---

## 🛠️ Tecnologías Utilizadas

| Tecnología | Propósito |
|------------|-----------|
| **Python 3.12** | Lenguaje base del proyecto |
| **Dash 4.x** | Framework para la interfaz web interactiva |
| **Plotly** | Generación de gráficas matemáticas interactivas |
| **SymPy** | Motor de cálculo simbólico (derivadas, integrales, límites) |
| **NumPy** | Cálculo numérico y generación de arreglos para gráficas |
| **Dash Bootstrap Components** | Componentes de UI con tema oscuro (`DARKLY`) |
| **uv** | Gestor de entornos y dependencias ultrarrápido |

---

## 🏗️ Arquitectura del Proyecto

El proyecto sigue una **arquitectura modular** que separa las responsabilidades en capas bien definidas, facilitando su mantenimiento y escalabilidad.

```text
calculo_interactivo/
│
├── app.py                          # Punto de entrada (enrutador principal)
├── pyproject.toml                  # Configuración del proyecto y dependencias
├── README.md                       # Este archivo
│
└── src/
    └── calculo_interactivo/
        ├── config.py               # Paleta de colores y constantes globales
        │
        ├── components/             # Componentes reutilizables
        │   └── sidebar.py          # Barra de navegación lateral
        │
        ├── layouts/                # Diseños visuales de cada módulo
        │   ├── inicio.py
        │   ├── derivadas.py
        │   ├── integrales.py
        │   ├── limites.py
        │   └── teoria.py
        │
        ├── logic/                  # Lógica matemática pura (SymPy/NumPy)
        │   ├── calculo.py
        │   ├── integrales.py
        │   └── limites.py
        │
        └── callbacks/              # Interactividad (eventos y actualizaciones)
            ├── derivadas_cb.py
            ├── integrales_cb.py
            └── limites_cb.py

```

---

## 🎯 Principios de Diseño

- **Separación de responsabilidades**: La lógica matemática (logic/) está completamente desacoplada de la interfaz (layouts/) y de la interactividad (callbacks/).

- **Modularidad**: Cada módulo (derivadas, integrales, límites) es independiente y puede modificarse sin afectar a los demás.

- **Escalabilidad**: Agregar un nuevo módulo solo requiere crear 3 archivos (layout, logic, callback) y registrar la ruta en app.py.

---

## 🚀 Instalación y Uso

Requisitos Previos

- Python 3.12.x
- uv (recomendado) o pip

Pasos para Ejecutar Localmente

1. Clonar el repositorio

```text
git clone https://github.com/Marbinseca/calculo_interactivo.git
cd calculo-interactivo

```
2. Crear y activar el entorno virtual con uv

``` text

uv venv --python 3.12
.venv\Scripts\Activate.ps1    # Windows (PowerShell)
source .venv/bin/activate     # Linux / macOS

```

3. Instalar dependencias

``` text

uv pip install -e .

```

4. Ejecutar la aplicación

``` text

python app.py

``` 

5. Abrir en el navegador

``` text

http://127.0.0.1:8050

``` 

---

## 🚀 Uso en línea

La aplicación está publicada y lista para ser utilizada directamente desde el navegador, sin necesidad de instalar nada:

**👉 [Acceder a Cálculo Interactivo](https://4109cd87-ca66-42d7-80a5-4e99951564dc.plotly.app/)**

> **Nota para docentes:** Si la aplicación muestra el mensaje *"App is stopped"*, es porque el plan gratuito de Plotly Cloud suspende las apps inactivas. Solo debe ingresar a [cloud.plotly.com](https://cloud.plotly.com), buscar la aplicación y hacer clic en **Actions > Start** para reactivarla. Se recomienda hacerlo unos minutos antes de iniciar la clase.

---

## 📚 Guía de Uso Pedagógico

La aplicación está diseñada para ser utilizada en el aula con estudiantes de media académica. Algunas actividades sugeridas:

- Derivadas: Pedir a los estudiantes que ingresen $f(x)=x^2$ y muevan el deslizador hasta $x=0$. Preguntar: ¿Por qué la pendiente es cero en ese punto?

- Integrales: Comparar  $\int_{0}^{1} x^2 \, dx$. con $\int_{-1}^{0} x^2 \, dx$. ¿Coinciden? ¿Por qué?

- Límites: Analizar el límite de $sin⁡(x)/x$ en $x=0$. ¿Qué pasa con los valores de la tabla cuando $δ$ disminuye?

- Teoría: Usar los acordeones como material de consulta antes de cada evaluación.

---

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Si deseas mejorar algún módulo o agregar nuevas funcionalidades (por ejemplo, series de Taylor, ecuaciones diferenciales básicas), por favor:

- Haz un fork del proyecto.

- Crea una rama con tu nueva característica (git checkout -b feature/nueva-caracteristica).

- Realiza un commit con tus cambios (git commit -m 'Añade nueva característica').

- Sube la rama (git push origin feature/nueva-caracteristica).

- Abre un Pull Request.

---

## 📜 Licencia

Este proyecto está bajo la licencia MIT. Puedes usarlo, modificarlo y distribuirlo libremente, siempre dando crédito al autor original. Ver el archivo LICENSE para más detalles.

---

🙏 Agradecimientos

- Al ecosistema de Python por herramientas tan poderosas como Dash, Plotly y SymPy.

- A los estudiantes que inspiraron este proyecto.

- A la comunidad de Dash Bootstrap Components por facilitar el diseño responsivo.


**"El cálculo no es memorizar fórmulas, es entender el cambio. Esta herramienta nace de esa convicción."**