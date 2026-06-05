# notas.py

import numpy as np

# Nombres de las notas musicales (12 por octava)
# Indexadas desde La (A) = indice 0, siguiendo la formula f(n) = 440 * 2^(n/12)
NOMBRES_NOTAS = ['La', 'La#', 'Si', 'Do', 'Do#', 'Re', 'Re#', 'Mi', 'Fa', 'Fa#', 'Sol', 'Sol#']


def frecuencia_a_nota(frecuencia):
    """
    Convierte una frecuencia (Hz) a la nota musical más cercana.
    Usa la fórmula inversa de f(n) = 440 * 2^(n/12):
        n = round(12 * log2(f / 440))

    Retorna:
        nombre_nota (str): ej. "Do4", "Mi3"
        frecuencia_ideal (float): frecuencia exacta de esa nota
        n (int): número de semitonos desde La4
    """
    if frecuencia <= 0:
        return "?", 0.0, 0

    # Numero de semitonos desde La4 (440 Hz)
    n = round(12 * np.log2(frecuencia / 440.0))

    # Frecuencia ideal de esa nota
    frecuencia_ideal = 440.0 * 2 ** (n / 12.0)

    # Nombre de la nota y octava
    # La4 = n=0, octava 4. Cada 12 semitonos sube una octava.
    # La está en el índice 0, y La4 corresponde a n=0.
    # La numeración de octava cambia en Do (indice 3 del arreglo).
    indice = n % 12  # posicion en la escala cromatica
    octava = 4 + (n + 9) // 12  # +9 porque Do es 9 semitonos antes de La en la misma octava

    nombre_nota = f"{NOMBRES_NOTAS[indice]}{octava}"

    return nombre_nota, frecuencia_ideal, n


def notas_de_frecuencias(lista_frecuencias):
    """
    Convierte una lista de frecuencias a sus notas correspondientes.

    Retorna:
        lista de tuplas (nombre_nota, frecuencia_ideal, n_semitonos)
    """
    return [frecuencia_a_nota(f) for f in lista_frecuencias]
