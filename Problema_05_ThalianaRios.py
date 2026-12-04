# ==============================================================================
# DATOS PERSONALES Y DEL PROYECTO
# Nombre: Thaliana Sofía Ríos Martínez
# Grupo: 213022_774
# Programa: Ingeniería de Sistemas (ECBTI)
# Asignatura: Fundamentos de Programación
# ==============================================================================

# R1: Crear la estructura de datos principal (Matriz de 4 recursos y 5 días)
matriz_horas = [
    ["Ana", 8, 8, 8, 8, 8],              # Total: 40 horas
    ["Luis", 9, 9, 9, 9, 6],             # Total: 42 horas
    ["Marta", 7.5, 7.5, 7.5, 7.5, 7.5],  # Total: 37.5 horas
    ["Pedro", 10, 8, 10, 8, 10]          # Total: 46 horas
]

# Constante definida para el límite de horas
LIMITE_HORAS = 40

# R2 y R3: Función que calcula la suma total y clasifica la jornada
def evaluar_jornada(horas_dias):
    """
    Calcula el total de horas semanales de un recurso y clasifica su jornada
    según si supera el límite establecido.
    
    Parámetros:
    horas_dias (list): Lista con las horas trabajadas de lunes a viernes.
    
    Retorna:
    tuple: Total de horas (float/int) y clasificación (str).
    """
    total_horas = 0
    
    # Suma las horas de los 5 días
    for horas in horas_dias:
        total_horas += horas

    # Lógica de negocio: Clasificación de la jornada
    if total_horas > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion

# R4: Generar el informe final en pantalla
def generar_informe(matriz):
    """
    Recorre la matriz e imprime el informe final de cada recurso.
    
    Parámetros:
    matriz (list): Matriz que contiene los nombres y las horas trabajadas.
    """
    print("=" * 60)
    print(f"{'RECURSO':<15} | {'TOTAL HORAS':<15} | {'CLASIFICACIÓN'}")
    print("=" * 60)

    # Ciclo for que recorre la matriz fila por fila
    for fila in matriz:
        nombre = fila[0]
        horas_semana = fila[1:] # Toma las horas de lunes a viernes (posiciones 1 a 5)

        # Se envían las horas a la función y se reciben los resultados
        total, clasificacion = evaluar_jornada(horas_semana)

        # Se imprime la línea con los datos alineados
        print(f"{nombre:<15} | {total:<15} | {clasificacion}")
    
    print("=" * 60)

# Ejecución del programa
if _name_ == "_main_":
    generar_informe(matriz_horas)