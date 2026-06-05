# Sistema de Análisis de Acordes mediante DFT

Proyecto final de Análisis de Señales.

## Objetivo

Analizar archivos WAV utilizando la Transformada Discreta de Fourier (DFT) para identificar acordes musicales a partir de los picos espectrales.

## Tecnologías

- Python
- NumPy
- SciPy
- Matplotlib

## Estructura

- audio_utils.py → carga de audio
- fft_utils.py → FFT y espectro
- interfaz.py → visualización e interacción
- notas.py → conversión frecuencia → nota
- acordes.py → detección de acordes
- main.py → programa principal

## Ejecución

```bash
python main.py
```
