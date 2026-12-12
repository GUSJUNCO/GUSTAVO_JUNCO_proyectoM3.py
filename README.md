# Proyecto Final M3S12 - Máquina de Galton

**Estudiante:** GUSTAVO JUNCO SILVAN
**Archivo principal:** GUSTAVO_JUNCO_proyectoM3.py

## 🎯 Descripción del Proyecto
Este repositorio contiene la entrega final del módulo de Fundamentos de Python. El proyecto simula el funcionamiento de una **Máquina de Galton** (un tablero de distribución de probabilidad), donde 3,000 canicas caen a través de 12 niveles de obstáculos, tomando decisiones aleatorias de izquierda o derecha en cada paso. Finalmente, los resultados se visualizan en un histograma.

## 🧠 Reflexión sobre el uso de Funciones y Módulos
Durante el desarrollo de este proyecto, comprendí la importancia de dividir un problema grande en partes pequeñas:

1. **Funciones propias:** Separar el código en `simular_canica()`, `graficar_resultados()` y `main()` hizo que el programa fuera mucho más fácil de leer y mantener. Cada función tiene una única responsabilidad, lo cual es una buena práctica de programación.
2. **Módulos (`import`):** El uso de `random` fue fundamental para darle realismo a la simulación, tomando decisiones sin intervención humana. Por otro lado, `matplotlib.pyplot` me permitió transformar una simple lista de números en una representación visual (el histograma), demostrando que Python no solo sirve para calcular, sino también para comunicar datos de forma visual.

El resultado final muestra claramente una **Campana de Gauss**, evidenciando que la probabilidad se concentra en el centro (contenedores 6, 7 y 8) y es mínima en los extremos.

## 🚀 Cómo ejecutar el código
1. Asegúrate de tener instalada la librería `matplotlib`. Si no la tienes, abre tu terminal y ejecuta: `pip install matplotlib`.
2. Ejecuta el archivo `GUSTAVO_JUNCO_proyectoM3.py`.
3. Se abrirá una ventana con el gráfico de la distribución de las 3,000 canicas.