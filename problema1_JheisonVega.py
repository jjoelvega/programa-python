"""
Fase 5 - Evaluación Final POA - Problema 1
Estudiante: Jheison Joel Vega Pérez - Grupo 213022_342

Herramienta que evalúa el nivel de compromiso de las sesiones de
clientes en una plataforma digital. Cada fila de la matriz tiene el
formato: [ID del cliente, Duración de la sesión (segundos), Número de clics]

Reglas de clasificación:
    - "Alto":  duración > 180 segundos  y  clics > 8
    - "Bajo":  duración < 60 segundos   o  clics < 3
    - "Medio": cualquier otro caso
"""

# Constantes con los umbrales de la regla de negocio
DURACION_ALTA = 180   # segundos: por encima de este valor la sesión es larga
CLICS_ALTOS = 8       # por encima de este valor hay mucha interacción
DURACION_BAJA = 60    # segundos: por debajo de este valor la sesión es corta
CLICS_BAJOS = 3       # por debajo de este valor hay poca interacción

# Matriz de datos iniciales: [ID del cliente, duración (s), número de clics]
SESIONES = [
    ["C001", 220, 12],   # sesión larga y con muchos clics
    ["C002", 45, 10],    # sesión muy corta
    ["C003", 150, 6],    # caso intermedio
    ["C004", 300, 2],    # sesión larga pero con pocos clics
    ["C005", 181, 9],    # justo por encima de ambos umbrales altos
    ["C006", 180, 15],   # duración exactamente en el límite (no supera 180)
    ["C007", 60, 3],     # justo en los límites bajos (no es menor)
    ["C008", 95, 8],     # clics exactamente en el límite alto (no supera 8)
]


def clasificar_compromiso(duracion, clics):
    """Devuelve la clasificación de compromiso de una sesión.

    Parámetros:
        duracion (int): duración de la sesión en segundos.
        clics (int): número de clics realizados en la sesión.

    Retorna:
        str: "Alto", "Bajo" o "Medio".
    """
    # Primero se evalúa "Alto": deben cumplirse las DOS condiciones (and)
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    # Luego "Bajo": basta con que se cumpla UNA de las condiciones (or)
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    # Si no es Alto ni Bajo, la sesión queda en nivel "Medio"
    else:
        return "Medio"


def sesion_valida(sesion):
    """Verifica que una fila de la matriz tenga datos correctos.

    Una sesión es válida si tiene 3 elementos, un ID no vacío y una
    duración y un número de clics enteros y no negativos.
    """
    # La fila debe tener exactamente 3 datos: ID, duración y clics
    if len(sesion) != 3:
        return False
    # Se separa la fila en tres variables (desempaquetado)
    id_cliente, duracion, clics = sesion
    # El ID no puede estar vacío ni tener solo espacios
    if str(id_cliente).strip() == "":
        return False
    # La duración y los clics deben ser números enteros
    if not isinstance(duracion, int) or not isinstance(clics, int):
        return False
    # Por último, ninguno de los dos valores puede ser negativo
    return duracion >= 0 and clics >= 0


def evaluar_sesiones(matriz):
    """Recorre la matriz y construye el informe de compromiso.

    Retorna una lista de filas [ID, duración, clics, clasificación] y un
    diccionario con el número de sesiones de cada nivel.
    """
    informe = []                                  # lista donde se guardan los resultados
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}   # contadores por nivel, inician en 0

    # Ciclo for: recorre la matriz fila por fila (una sesión a la vez)
    for sesion in matriz:
        # Si la fila tiene datos incorrectos se avisa y se pasa a la siguiente
        if not sesion_valida(sesion):
            print(f"Advertencia: se omite la sesión con datos inválidos: {sesion}")
            continue  # salta el resto del ciclo para esta fila
        # Se toman los tres datos de la sesión
        id_cliente, duracion, clics = sesion
        # Se llama a la función que aplica la lógica de negocio
        nivel = clasificar_compromiso(duracion, clics)
        # Se agrega una fila al informe con los datos y su clasificación
        informe.append([id_cliente, duracion, clics, nivel])
        # Se suma 1 al contador del nivel obtenido (acumulador)
        conteo[nivel] += 1
    return informe, conteo


def mostrar_informe(informe, conteo):
    """Imprime el informe con el ID del cliente y su clasificación final."""
    # Encabezado del informe ("=" * 52 imprime una línea de 52 signos)
    print("=" * 52)
    print("   INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 52)
    # Títulos de las columnas: < alinea a la izquierda, > a la derecha
    print(f"{'ID Cliente':<12}{'Duración (s)':>14}{'Clics':>8}{'Compromiso':>16}")
    print("-" * 52)
    # Ciclo for: imprime una línea por cada sesión clasificada
    for id_cliente, duracion, clics, nivel in informe:
        print(f"{id_cliente:<12}{duracion:>14}{clics:>8}{nivel:>16}")
    print("-" * 52)
    # Resumen: total de sesiones y cuántas hay en cada nivel
    print(f"Total de sesiones evaluadas: {len(informe)}")
    for nivel in conteo:
        print(f"  Compromiso {nivel:<6}: {conteo[nivel]} sesión(es)")
    print("=" * 52)


def main():
    """Función principal del programa."""
    # Paso 1: clasificar todas las sesiones de la matriz
    informe, conteo = evaluar_sesiones(SESIONES)
    # Paso 2: mostrar el informe final en la consola
    mostrar_informe(informe, conteo)


# Este bloque hace que main() se ejecute solo cuando se corre este archivo
if __name__ == "__main__":
    main()
    