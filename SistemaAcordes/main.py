from audio_utils import cargar_audio
from fft_utils import obtener_espectro
from interfaz import mostrar_espectro

fs, audio = cargar_audio('C:\\Users\\caasi\\OneDrive\\Escritorio\\Nueva carpeta\\Acordes\\Acorde_01.wav')

frecuencias, magnitud_db = obtener_espectro(audio, fs, espectro_completo=True)


frecuencias_seleccionadas = mostrar_espectro(frecuencias, magnitud_db)


print(f"Frecuencias seleccionadas por el usuario: ")
for f in frecuencias_seleccionadas:
    print(f"Frecuencia seleccionada: {f:.2f} Hz")


