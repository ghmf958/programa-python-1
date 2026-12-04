"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes
"""

# ---------------------------------------------------------------
# Constantes (umbrales de la lógica de negocio)
# ---------------------------------------------------------------
DURACION_ALTA = 180   # segundos
CLICS_ALTOS = 8
DURACION_BAJA = 60    # segundos
CLICS_BAJOS = 3


# ---------------------------------------------------------------
# Módulo: clasificación de compromiso
# ---------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """Retorna 'Alto', 'Medio' o 'Bajo' según duración y número de clics."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


# ---------------------------------------------------------------
# Módulo: informe
# ---------------------------------------------------------------
def mostrar_informe(sesiones):
    """Recorre la matriz y muestra el ID del cliente y su clasificación."""
    print("=" * 40)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Clasificación':<15}")
    print("-" * 40)
    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{clasificacion:<15}")
    print("=" * 40)


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    # Matriz: [ID del Cliente, Duración (segundos), Número de clics]
    sesiones = [
        [101, 240, 12],   # Alto
        [102, 45, 10],    # Bajo (duración < 60)
        [103, 150, 6],    # Medio
        [104, 300, 2],    # Bajo (clics < 3)
        [105, 200, 8],    # Medio (clics no es > 8)
        [106, 181, 9],    # Alto
    ]

    mostrar_informe(sesiones)


main()
