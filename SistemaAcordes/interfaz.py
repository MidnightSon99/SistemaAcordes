# interfaz.py

import matplotlib.pyplot as plt
from notas import frecuencia_a_nota


def mostrar_espectro(frecuencias, magnitud_db):
    """
    Muestra el espectro de frecuencias e intercepta clics del usuario.
    Al hacer clic en un pico, marca la frecuencia y muestra la nota musical.

    Retorna:
        frecuencias_seleccionadas (list[float]): frecuencias en Hz elegidas por el usuario
    """

    frecuencias_seleccionadas = []

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(frecuencias, magnitud_db, color='steelblue', linewidth=0.8)

    ax.set_title("Espectro de Frecuencia — Haz clic en los picos para seleccionarlos")
    ax.set_xlabel("Frecuencia (Hz)")
    ax.set_ylabel("Magnitud (dB)")
    ax.set_xlim(left=0, right=max(frecuencias) if len(frecuencias) > 0 else 5000)
    ax.grid(True, alpha=0.4)

    # Instrucciones en el grafico
    ax.text(
        0.99, 0.97,
        "Clic izquierdo: marcar pico\nCerrar ventana: analizar acorde",
        transform=ax.transAxes,
        fontsize=8,
        verticalalignment='top',
        horizontalalignment='right',
        bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.7)
    )

    colores = ['red', 'green', 'purple', 'orange', 'brown', 'magenta']

    def onclick(event):
        if event.xdata is None or event.ydata is None:
            return

        frecuencia = event.xdata

        # Convertir frecuencia a nota musical
        nombre_nota, frecuencia_ideal, n = frecuencia_a_nota(frecuencia)

        frecuencias_seleccionadas.append(frecuencia)
        idx = len(frecuencias_seleccionadas) - 1
        color = colores[idx % len(colores)]

        print(f"  [{idx+1}] {frecuencia:.2f} Hz → {nombre_nota} (ideal: {frecuencia_ideal:.2f} Hz)")

        # Marcar el punto en la grafica
        ax.plot(frecuencia, event.ydata, marker='o', color=color, markersize=8, zorder=5)

        # Anotacion con frecuencia y nota
        ax.annotate(
            f"{frecuencia:.1f} Hz\n{nombre_nota}",
            xy=(frecuencia, event.ydata),
            xytext=(frecuencia + max(frecuencias)*0.01, event.ydata + 1.5),
            fontsize=8,
            color=color,
            bbox=dict(boxstyle='round,pad=0.2', facecolor='white', edgecolor=color, alpha=0.8)
        )

        fig.canvas.draw()

    fig.canvas.mpl_connect("button_press_event", onclick)

    print("\nVentana del espectro abierta.")
    print("Haz clic en los picos más prominentes y cierra la ventana cuando termines.\n")

    plt.tight_layout()
    plt.show()

    return frecuencias_seleccionadas
