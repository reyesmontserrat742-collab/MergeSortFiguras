import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.patches as patches

# -------------------------------------------------------
# MERGE SORT CON ANIMACIÓN MEJORADA
# -------------------------------------------------------

pasos = []  # Aquí guardaremos los estados intermedios

def merge_sort(figuras):
    # Guardar el estado inicial
    pasos.append(list(figuras))
    
    if len(figuras) <= 1:
        return figuras

    mid = len(figuras) // 2
    izquierda = merge_sort(figuras[:mid])
    derecha = merge_sort(figuras[mid:])

    resultado = merge(izquierda, derecha)
    pasos.append(list(resultado))  # Guardamos el estado en cada merge
    return resultado

def merge(izquierda, derecha):
    resultado = []
    i = j = 0

    while i < len(izquierda) and j < len(derecha):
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
# VISUALIZACIÓN MEJORADA
# -------------------------------------------------------

# Mapeo de colores español a inglés
mapeo_colores = {
    "azul": "blue",
    "rojo": "red", 
    "negro": "black",
    "verde": "green",
    "amarillo": "yellow",
    "naranja": "orange",
    "morado": "purple",
    "rosa": "pink"
}

def dibujar_figura(ax, figura, x, y, size=0.8):
    """Dibuja una figura en la posición especificada"""
    color_espanol, relleno, tipo = figura
    
    # Convertir color español a inglés
    color = mapeo_colores.get(color_espanol, "blue")  # default a blue si no encuentra
    
    # Definir colores con transparencia para figuras no rellenas
    if relleno:
        facecolor = color
        alpha = 1.0
    else:
        facecolor = 'white'
        alpha = 0.3
    
    edgecolor = color
    linewidth = 2
    
    if tipo == "círculo":
        shape = patches.Circle((x, y), size/2, facecolor=facecolor, 
                              edgecolor=edgecolor, linewidth=linewidth, alpha=alpha)
    elif tipo == "cuadrado":
        shape = patches.Rectangle((x-size/2, y-size/2), size, size, 
                                 facecolor=facecolor, edgecolor=edgecolor, 
                                 linewidth=linewidth, alpha=alpha)
    elif tipo == "triángulo":
        points = [(x, y+size/2), (x-size/2, y-size/2), (x+size/2, y-size/2)]
        shape = patches.Polygon(points, facecolor=facecolor, 
                               edgecolor=edgecolor, linewidth=linewidth, alpha=alpha)
    elif tipo == "rectángulo":
        shape = patches.Rectangle((x-size/2, y-size/3), size, size*2/3, 
                                 facecolor=facecolor, edgecolor=edgecolor, 
                                 linewidth=linewidth, alpha=alpha)
    else:
        # Figura por defecto (círculo)
        shape = patches.Circle((x, y), size/2, facecolor=facecolor, 
                              edgecolor=edgecolor, linewidth=linewidth, alpha=alpha)
    
    ax.add_patch(shape)
    
    # Añadir etiqueta con información (mantenemos el nombre en español para mostrar)
    ax.text(x, y-0.7, f"{color_espanol}\n{'relleno' if relleno else 'vacío'}", 
            ha='center', va='center', fontsize=8)

def animar(figuras):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_title("Ordenamiento con Merge Sort - Visualización Animada", fontsize=14, fontweight='bold')
    ax.set_xlim(0, len(figuras) + 1)
    ax.set_ylim(-1, 2)
    ax.axis("off")
    
    def actualizar(frame):
        ax.clear()
        ax.set_xlim(0, len(figuras) + 1)
        ax.set_ylim(-1, 2)
        ax.axis("off")
        ax.set_title("Ordenamiento con Merge Sort - Visualización Animada", 
                    fontsize=14, fontweight='bold')
        
        estado = pasos[frame]
        
        # Dibujar cada figura
        for i, figura in enumerate(estado):
            dibujar_figura(ax, figura, i + 0.5, 0.5)
        
        # Actualizar información del paso
        ax.text(0.5, 1.8, f"Paso: {frame}/{len(pasos)-1}", 
               ha="center", va="center", fontsize=12, 
               bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue"))
        
        # Añadir números de posición
        for i in range(len(estado)):
            ax.text(i + 0.5, -0.3, str(i), ha='center', va='center', fontsize=10)
        
        return []

    # Crear animación con intervalo más corto para mejor visualización
    ani = animation.FuncAnimation(fig, actualizar, frames=len(pasos), 
                                interval=800, repeat=False, blit=False)
    
    plt.tight_layout()
    plt.show()
    
    return ani

# -------------------------------------------------------
# PROGRAMA PRINCIPAL
# -------------------------------------------------------
if __name__ == "__main__":
    figuras = [
        ("azul", True, "triángulo"),
        ("rojo", True, "círculo"),
        ("negro", True, "cuadrado"),
        ("negro", False, "rectángulo"),
        ("azul", False, "círculo"),
        ("rojo", False, "triángulo"),
        ("azul", True, "cuadrado")
    ]

    print("FIGURAS ORIGINALES:")
    for i, f in enumerate(figuras):
        print(f"{i}: {f}")

    # Reiniciar pasos
    pasos = []
    
    # Ejecutar merge sort y guardar pasos
    ordenadas = merge_sort(figuras)

    print("\nFIGURAS ORDENADAS:")
    for i, f in enumerate(ordenadas):
        print(f"{i}: {f}")

    print(f"\nTotal de pasos en la animación: {len(pasos)}")

    # Ejecutar animación
    animar(figuras)