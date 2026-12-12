# ==============================================================================
# PROYECTO FINAL M3S12 - FUNDAMENTOS DE PYTHON
# Archivo: GUSTAVO_JUNCO_proyectoM3.py
# Descripción: Simulación de la Máquina de Galton y visualización de datos.
# ==============================================================================

import random
import matplotlib.pyplot as plt

def simular_canica(niveles=12):
    """
    Simula la caída de una sola canica a través de los niveles.
    Retorna un número entero (el contenedor final).
    """
    posicion = 0
    
    # Bucle para recorrer cada nivel de la máquina
    for i in range(niveles):
        # random.choice decide aleatoriamente si va a la izquierda (0) o derecha (1)
        direccion = random.choice([0, 1])
        
        # Si la decisión es 1, la canica se desplaza a la derecha (suma 1 a la posición)
        if direccion == 1:
            posicion += 1
            
    # Sumamos 1 porque los contenedores se cuentan del 1 al 13, no del 0 al 12
    contenedor_final = posicion + 1
    
    # Retornamos el resultado para que pueda ser guardado
    return contenedor_final


def graficar_resultados(lista_datos):
    """
    Recibe la lista con los resultados de las canicas y genera un histograma.
    """
    # Creamos la figura del gráfico con un tamaño adecuado
    plt.figure(figsize=(10, 6))
    
    # Agregamos los títulos solicitados en la rúbrica de evaluación
    plt.title("Distribución de canicas")
    plt.xlabel("Distribución de canicas")
    plt.ylabel("Cantidad de canicas")
    
    # Generamos el histograma. 
    # Usamos bins=range(1, 15) para que las barras caigan exactamente en los contenedores 1 al 13.
    plt.hist(lista_datos, bins=range(1, 15), align='left', color='skyblue', edgecolor='black')
    
    # Mostramos el gráfico en pantalla
    plt.show()


def main():
    """
    Función principal que ejecuta la simulación masiva y llama a la gráfica.
    """
    print("Iniciando la simulación de las 3,000 canicas...")
    
    # Creamos una lista vacía para almacenar los resultados
    lista_canicas = []
    
    # Bucle para simular 3000 canicas
    for i in range(3000):
        # Llamamos a la función y guardamos el valor de retorno en una variable
        resultado = simular_canica()
        # Agregamos ese resultado a nuestra lista
        lista_canicas.append(resultado)
        
    print("Simulación terminada. Generando gráfico...")
    
    # Pasamos la lista con los 3000 datos a la función que dibuja el gráfico
    graficar_resultados(lista_canicas)


# Bloque de ejecución principal
if __name__ == "__main__":
    main()