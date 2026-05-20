# ============================================================
#  Problema 1-Fase 5
#  Estudiante: Manuel Santiago Garzón Ramos 
#  Documento: 1074415927
#  Curso: Fundamentos de Programación - UNAD (213022)
# ============================================================

# --- Datos Iniciales ---
# Formato de cada fila: [ID Cliente, Duración (segundos), Eventos Clics]
sesiones = [
    ["C001", 210, 12],   # Alto: duración > 180 y clics > 8
    ["C002", 45,  5],    # Bajo: duración < 60
    ["C003", 120, 6],    # Medio: no cumple ni Alto ni Bajo
    ["C004", 200, 2],    # Bajo: clics < 3
    ["C005", 95,  9],    # Medio: duración no supera 180
    ["C006", 185, 10],   # Alto: duración > 180 y clics > 8
    ["C007", 30,  1],    # Bajo: duración < 60 y clics < 3
]


# --- Módulo (Función) de Clasificación ---
def clasificar_compromiso(duracion, clics):
    """
    Determina el nivel de compromiso de una sesión.

    Parámetros:
        duracion (int): Duración de la sesión en segundos.
        clics    (int): Cantidad de eventos clic registrados.

    Retorna:
        str: "Alto", "Medio" o "Bajo".
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# --- Generación del Informe ---
def generar_informe(matriz_sesiones):
    """
    Recorre la matriz de sesiones, clasifica cada una
    e imprime el informe final.

    Parámetro:
        matriz_sesiones (list): Matriz con los datos de sesiones.
    """
    print("=" * 45)
    print("   INFORME DE NIVEL DE COMPROMISO DE SESIONES")
    print("=" * 45)
    print(f"{'ID Cliente':<12} {'Duración (s)':<15} {'Clics':<8} {'Nivel'}")
    print("-" * 45)

    for fila in matriz_sesiones:
        id_cliente = fila[0]
        duracion   = fila[1]
        clics      = fila[2]

        nivel = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<12} {duracion:<15} {clics:<8} {nivel}")

    print("=" * 45)


# --- Punto de Entrada Principal ---
generar_informe(sesiones)