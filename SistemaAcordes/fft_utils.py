#fft_utils.py

import numpy as np
from scipy import fft


def Aplicar_Ventana(audio):
    #Aplica una ventana de Hanning a la señal
    
    ventana = np.hanning(len(audio))
    
    return audio * ventana

def Calcular_FFT(audio):
    #Calcular la transformada de Fourier de la señal
    X = fft.fft(audio)
    
    print(f"Calculando FFT..., {X.shape[0]} muestras procesadas")
    return X

def obtener_espectro(audio, fs, espectro_completo= False):
    #Obtener el espectro de frecuencias  y la magnitud de la señal
    
    audio = Aplicar_Ventana(audio)
    
    #Transformada de Fourier
    x = Calcular_FFT(audio)
    
    #Numero de muestras
    N = len(audio)
    
    #Magnitud de la señal
    magnitud = np.abs(x) 
    
    #Frecuencias correspondientes a cada componente de la FFT
    frecuencias = np.fft.fftfreq(N, d=1/fs)
    
    if not espectro_completo:
        #Solo las frecuencias positivas
        frecuencias = frecuencias[:N//2]
        magnitud = magnitud[:N//2]

    #Convertir a decibelios
    magnitud_db = 20 * np.log10(magnitud + 1e-10)

    # Limitar a rango musical útil
    mask = frecuencias <= 2000
    return frecuencias[mask], magnitud_db[mask]