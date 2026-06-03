#audio_utils.py
from scipy.io import wavfile
import numpy as np

def cargar_audio(ruta):
    
    fs, audio = wavfile.read(ruta)
    
    if len(audio.shape) > 1:
        audio = np.mean(audio, axis=1).astype(np.int16)
    
    return fs, audio

