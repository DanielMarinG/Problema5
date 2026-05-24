"""
Problema 5 - Horas trabajadas por recurso

Conceptos aplicados:
- Variables y constantes.
- Matriz/lista bidimensional.
- Funciones.
- Estructuras condicionales.
- Estructuras repetitivas.
"""

HORAS_ESTANDAR = 40 # Constante para horas estándar semanales


def calcular_jornada(recurso): # Función para calcular el total de horas y clasificar la jornada
    """Calcula el total semanal y clasifica la jornada de un recurso."""
    nombre = recurso[0]
    horas = recurso[1:]
    total_horas = sum(horas)

    if total_horas > HORAS_ESTANDAR:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estandar o inferior"

    return nombre, total_horas, clasificacion


def main(): # Función principal para ejecutar el programa
    matriz_horas = [
        ["Ana", 8, 8, 8, 8, 8],
        ["Carlos", 9, 8, 9, 8, 8],
        ["Daniela", 7, 8, 7, 8, 7],
        ["Miguel", 10, 9, 8, 9, 7],
    ]

    print("Reporte de horas trabajadas en la semana")
    print("-" * 50)
    print(f"{'Recurso':<12}{'Total horas':<15}{'Clasificacion'}")
    print("-" * 50)

    for recurso in matriz_horas: # Itera sobre cada recurso en la matriz y calcula su jornada
        nombre, total_horas, clasificacion = calcular_jornada(recurso)
        print(f"{nombre:<12}{total_horas:<15}{clasificacion}")


if __name__ == "__main__": # Punto de entrada del programa
    main() # Ejecuta la función principall
