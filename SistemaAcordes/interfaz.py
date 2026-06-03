# interfaz.py

import matplotlib.pyplot as plt


def mostrar_espectro(frecuencias, magnitud_db):

    frecuencias_seleccionadas = []

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(frecuencias, magnitud_db)

    ax.set_title("Espectro de Frecuencia")
    ax.set_xlabel("Frecuencia (Hz)")
    ax.set_ylabel("Magnitud (dB)")

    ax.grid(True)

    def onclick(event):

        if event.xdata is None:
            return

        frecuencia = event.xdata

        frecuencias_seleccionadas.append(frecuencia)

        print(f"Frecuencia seleccionada: {frecuencia:.2f} Hz")

        ax.plot(
            frecuencia,
            event.ydata,
            marker="o"
        )

        ax.annotate(
            f"{frecuencia:.1f} Hz",
            (frecuencia, event.ydata)
        )

        fig.canvas.draw()

    fig.canvas.mpl_connect(
        "button_press_event",
        onclick
    )

    plt.show()

    return frecuencias_seleccionadas