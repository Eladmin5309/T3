import matplotlib.pyplot as plt
import pandas as pd
from math import comb

print("Calidad en la Producción: Un inspector de calidad extrae al azar 2 artículos de un lote que contiene 3 artículos defectuosos, 2 con fallas menores y 5 perfectos. Sea X el número de artículos defectuosos elegidos e Y el número de artículos con fallas menores.Construye la tabla de la función de probabilidad conjunta f(x, y) para todas las combinaciones posibles de X e Y.Determina la función acumulativa conjunta F(1, 1), que representa la probabilidad de obtener como máximo un artículo defectuoso y uno con fallas menores.")
# --- PARTE 1: CÁLCULOS ---
def f_conjunta(x, y):
    """Calcula f(x, y) usando combinatorias."""
    if x + y > 2 or x < 0 or y < 0:
        return 0

    total_ways = comb(10, 2)  # 45
    favorables = comb(3, x) * comb(2, y) * comb(5, 2 - x - y)
    return favorables / total_ways


# Generar datos para la tabla y las gráficas
data = []
x_vals = [0, 1, 2]
y_vals = [0, 1, 2]
f_1_1 = 0

print("a) Tabla de Probabilidad Conjunta f(x, y):")
print(f"{'x':<5} {'y':<5} {'f(x,y)':<12} {'Fracción'}")
print("-" * 35)

for x in x_vals:
    for y in y_vals:
        prob = f_conjunta(x, y)
        if x + y <= 2:
            frac = f"{comb(3, x) * comb(2, y) * comb(5, 2 - x - y)}/45"
            print(f"{x:<5} {y:<5} {prob:.4f}      {frac}")
            data.append((x, y, prob))
            # Cálculo de F(1, 1) -> P(X <= 1, Y <= 1)
            if x <= 1 and y <= 1:
                f_1_1 += prob

print("-" * 35)
print(f"b) Función Acumulativa Conjunta F(1, 1) = {f_1_1:.4f}")

# --- PARTE 2: GRÁFICAS ---
fig = plt.figure(figsize=(14, 6))

# Gráfica 1: Barras 3D de la conjunta
ax1 = fig.add_subplot(121, projection='3d')
for x, y, prob in data:
    ax1.bar3d(x, y, 0, 0.5, 0.5, prob, color='skyblue', edgecolor='black', alpha=0.8)

ax1.set_title('Distribución Conjunta f(x, y)')
ax1.set_xlabel('Defectuosos (X)')
ax1.set_ylabel('Fallas Menores (Y)')
ax1.set_zlabel('Probabilidad')

# Gráfica 2: Mapa de calor (Heatmap) para visualizar intensidades
ax2 = fig.add_subplot(122)
prob_matrix = [[f_conjunta(x, y) for x in x_vals] for y in y_vals]
im = ax2.imshow(prob_matrix, origin='lower', cmap='YlGnBu')
plt.colorbar(im, ax=ax2, label='Probabilidad')

ax2.set_xticks(x_vals)
ax2.set_yticks(y_vals)
ax2.set_title('Mapa de Calor de Probabilidades')
ax2.set_xlabel('Defectuosos (X)')
ax2.set_ylabel('Fallas Menores (Y)')

# Añadir valores numéricos al heatmap
for i in range(3):
    for j in range(3):
        ax2.text(j, i, f'{prob_matrix[i][j]:.3f}', ha='center', va='center', color='black')

plt.tight_layout()
plt.show()