import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.animation as animation

# -------------------------------------------------------
# MERGE SORT VISUAL CON RESALTADO
# -------------------------------------------------------

pasos = []  # Estados del arreglo
comparaciones = []  # Pares de índices que se comparan en cada paso

def merge_sort(figuras):
    if len(figuras) <= 1:
        return figuras

    mid = len(figuras) // 2
    izquierda = merge_sort(figuras[:mid])
    derecha = merge_sort(figuras[mid:])

    resultado = merge(izquierda, derecha)
    pasos.append(list(resultado))  # Guardar estado del merge
    return resultado

def merge(izquierda, derecha):
    resultado = []
    i = j = 0

    while i < len(izquierda) and j < len(derecha):
        # Guardar comparación
        comparaciones.append((izquierda[i], derecha[j]))

        if izquierda[i][0] < derecha[j][0]:
            resultado.append(izquierda[i])
            i += 1
        elif izquierda[i][0] > derecha[j][0]:
            resultado.append(derecha[j])
            j += 1
        else:
            if izquierda[i][1] and not derecha[j][1]:
                resultado.append(izquierda[i])
                i += 1
            else:
                resultado.append(derecha[j])
                j += 1

    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado


# -------------------------------------------------------
# VISUALIZACIÓN CON FIGURAS
# -------------------------------------------------------

def dibujar_estado(ax, estado, comparando=None):
    ax.clear()
    ax.set_xlim(0, len(estado))
    ax.set_ylim(0, 2)
    ax.axis("off")

    for i, (color, relleno, forma) in enumerate(estado):
        x = i + 0.5
        y = 1

        # Resaltar si está siendo comparado
        edge = "yellow" if comparando and (color, relleno, forma) in comparando else color

        if forma == "círculo":
            circle = patches.Circle((x, y), 0.3, edgecolor=edge, facecolor=color if relleno else "white", linewidth=2)
            ax.add_patch(circle)
        elif forma == "cuadrado":
            square = patches.Rectangle((x-0.3, y-0.3), 0.6, 0.6, edgecolor=edge, facecolor=color if relleno else "white", linewidth=2)
            ax.add_patch(square)
        elif forma == "rectángulo":
            rect = patches.Rectangle((x-0.4, y-0.2), 0.8, 0.4, edgecolor=edge, facecolor=color if relleno else "white", linewidth=2)
            ax.add_patch(rect)
        elif forma == "triángulo":
            triangle = patches.Polygon([[x, y+0.3], [x-0.3, y-0.3], [x+0.3, y-0.3]], edgecolor=edge, facecolor=color if relleno else "white", linewidth=2)
            ax.add_patch(triangle)

def animar(figuras):
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.set_title("Merge Sort - Ordenamiento de Figuras")

    def actualizar(frame):
        estado = pasos[frame]
        comparando = comparaciones[frame] if frame < len(comparaciones) else None
        dibujar_estado(ax, estado, comparando)

    ani = animation.FuncAnimation(fig, actualizar, frames=len(pasos), interval=1500, repeat=False)
    plt.show()


# -------------------------------------------------------
# PROGRAMA PRINCIPAL
# -------------------------------------------------------
if __name__ == "__main__":
    figuras = [
        ("azul", True, "triángulo"),
        ("rojo", True, "círculo"),
        ("negro", True, "cuadrado"),
        ("negro", False, "rectángulo"),
        ("azul", False, "círculo")
    ]

    print("FIGURAS ORIGINALES:")
    for f in figuras:
        print(f)

    # Ejecutar merge sort y guardar pasos
    ordenadas = merge_sort(figuras)

    print("\nFIGURAS ORDENADAS:")
    for f in ordenadas:
        print(f)

    # Animación
    animar(figuras)
