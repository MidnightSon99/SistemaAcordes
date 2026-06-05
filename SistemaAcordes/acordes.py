# acordes.py

import numpy as np

# Plantillas de acordes: nombre -> intervalos en semitonos desde la fundamental
# El orden importa: Mayor y Menor tienen prioridad por ser los más comunes
PLANTILLAS_ACORDES = [
    ("Mayor",  [0, 4, 7]),    # fundamental + tercera mayor + quinta justa
    ("Menor",  [0, 3, 7]),    # fundamental + tercera menor + quinta justa
    ("Sus4",   [0, 5, 7]),    # suspendido cuarta
    ("Sus2",   [0, 2, 7]),    # suspendido segunda
    ("Maj7",   [0, 4, 7, 11]),
    ("m7",     [0, 3, 7, 10]),
    ("7",      [0, 4, 7, 10]),
]

NOMBRES_NOTAS = ['La', 'La#', 'Si', 'Do', 'Do#', 'Re', 'Re#', 'Mi', 'Fa', 'Fa#', 'Sol', 'Sol#']


def identificar_acorde(lista_n_semitonos):
    """
    Dado un conjunto de semitonos (enteros, relativos a La4=0),
    intenta identificar el acorde mayor o menor que mejor encaja.

    Estrategia:
      - Para cada posible fundamental (cada clase de nota del conjunto),
        calcula los intervalos relativos del resto de notas.
      - Compara con las plantillas de acordes.
      - Prioriza Mayor/Menor si hay coincidencia exacta de los 3 intervalos clave.

    Retorna:
        resultado (str): ej. "Do Mayor", "La Menor", "No identificado"
        detalle (dict): información adicional del análisis
    """
    if len(lista_n_semitonos) < 2:
        return "Selecciona al menos 2 notas", {}

    # Clases de nota únicas (mod 12) para eliminar octavas duplicadas
    clases = list(set(n % 12 for n in lista_n_semitonos))

    mejor_score = -1
    mejor_resultado = "No identificado"
    mejor_detalle = {}

    for fundamental in clases:
        intervalos = sorted(set((c - fundamental) % 12 for c in clases))

        for tipo, plantilla in PLANTILLAS_ACORDES:
            coincidencias = sum(1 for intervalo in plantilla if intervalo in intervalos)
            # Score ponderado: coincidencias exactas / tamaño de plantilla
            # Bonus si es Mayor o Menor (más relevantes para el proyecto)
            score = coincidencias / len(plantilla)
            if tipo in ("Mayor", "Menor") and coincidencias == len(plantilla):
                score += 0.5  # prioridad para acordes triadas perfectas

            if score > mejor_score:
                mejor_score = score
                nombre_fundamental = NOMBRES_NOTAS[fundamental % 12]
                mejor_resultado = f"{nombre_fundamental} {tipo}"
                mejor_detalle = {
                    "fundamental": nombre_fundamental,
                    "tipo": tipo,
                    "intervalos_detectados": intervalos,
                    "plantilla": plantilla,
                    "score": round((coincidencias / len(plantilla)) * 100, 1),
                }

    return mejor_resultado, mejor_detalle


def analizar_seleccion(lista_frecuencias, lista_notas_info):
    """
    Recibe las frecuencias seleccionadas por el usuario y su info de nota,
    imprime la tabla de análisis y devuelve el acorde sugerido.

    Parámetros:
        lista_frecuencias: [float] frecuencias en Hz
        lista_notas_info: [(nombre, freq_ideal, n)] de notas.py
    """
    if not lista_frecuencias:
        print("No hay frecuencias seleccionadas.")
        return

    print("\n" + "="*55)
    print("  ANÁLISIS DE FRECUENCIAS SELECCIONADAS")
    print("="*55)
    print(f"  {'#':<4} {'Frec. (Hz)':<14} {'Nota':<8} {'Ideal (Hz)':<14} {'Semitono'}")
    print("-"*55)

    n_semitonos = []
    for i, (f, (nombre, f_ideal, n)) in enumerate(zip(lista_frecuencias, lista_notas_info), 1):
        print(f"  {i:<4} {f:<14.2f} {nombre:<8} {f_ideal:<14.2f} {n}")
        n_semitonos.append(n)

    print("="*55)

    acorde, detalle = identificar_acorde(n_semitonos)

    if detalle:
        print(f"\n  Intervalos detectados: {detalle['intervalos_detectados']}")
        print(f"  Plantilla comparada:   {detalle['plantilla']}")
        print(f"  Coincidencia:          {detalle['score']}%")

    print(f"\n  ► ACORDE SUGERIDO: {acorde}")
    print("="*55 + "\n")

    return acorde
