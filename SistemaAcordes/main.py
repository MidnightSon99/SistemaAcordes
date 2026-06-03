# main.py

import os
from audio_utils import cargar_audio
from fft_utils import obtener_espectro
from interfaz import mostrar_espectro
from notas import notas_de_frecuencias
from acordes import analizar_seleccion


def seleccionar_archivo():
    """
    Solicita al usuario la ruta del archivo WAV.
    Acepta ruta absoluta o nombre de archivo en el directorio actual.
    """
    print("=" * 55)
    print("  SISTEMA DE ANÁLISIS DE ACORDES MEDIANTE DFT")
    print("=" * 55)

    while True:
        ruta = input("\nIngresa la ruta del archivo WAV: ").strip()

        # Quitar comillas si el usuario las puso
        ruta = ruta.strip('"').strip("'")

        if os.path.isfile(ruta):
            return ruta

        # Intentar en el directorio actual
        ruta_local = os.path.join(os.getcwd(), ruta)
        if os.path.isfile(ruta_local):
            return ruta_local

        print(f"  ✗ Archivo no encontrado: {ruta}")
        print("  Verifica la ruta e intenta de nuevo.")


def main():
    # 1. Seleccionar archivo
    ruta = seleccionar_archivo()
    print(f"\n  Cargando: {os.path.basename(ruta)}")

    # 2. Cargar audio
    fs, audio = cargar_audio(ruta)
    print(f"  Tasa de muestreo: {fs} Hz | Muestras: {len(audio)}")

    # 3. Calcular espectro (solo frecuencias positivas)
    frecuencias, magnitud_db = obtener_espectro(audio, fs, espectro_completo=False)

    # 4. Mostrar espectro e interactuar con el usuario
    print("\nMostrando espectro. Selecciona los picos con clic:")
    frecuencias_seleccionadas = mostrar_espectro(frecuencias, magnitud_db)

    # 5. Convertir frecuencias a notas
    if not frecuencias_seleccionadas:
        print("No se seleccionaron frecuencias. Cerrando.")
        return

    notas_info = notas_de_frecuencias(frecuencias_seleccionadas)

    # 6. Analizar e identificar acorde
    analizar_seleccion(frecuencias_seleccionadas, notas_info)


if __name__ == "__main__":
    main()
