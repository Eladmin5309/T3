import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import dblquad

# --- PARTE 1: DEFINICIÓN DE FUNCIONES ---
def f_densidad(y, x):
    return 1.5 * (x**2 + y**2)

def F_acumulada(x, y):
    if 0 <= x <= 1 and 0 <= y <= 1:
        return 0.5 * x * y * (x**2 + y**2)
    return 1.0 if x > 1 and y > 1 else 0

# --- PARTE 2: CÁLCULOS ---
# Probabilidad P(X <= 0.5, Y <= 0.5) = F(0.5, 0.5)
prob_punto = F_acumulada(0.5, 0.5)

# Verificación con integración numérica
prob_num, _ = dblquad(f_densidad, 0, 0.5, lambda x: 0, lambda x: 0.5)

print("-" * 50)
print("PROBLEMA: Consumo de Recursos: Una gasolinera tiene un tanque de combustible (X) y un tanque de aceite (Y). Debido a su capacidad, la proporción de volumen ocupado en ambos tanques se modela con la función de densidad conjunta:f(x, y) = \frac{3}{2}(x^2 + y^2)para 0 \le x \le 1 y 0 \le y \le 1.Calcula la función de distribución acumulada conjunta F(x, y) mediante la integración doble de la función de densidad.Determina la probabilidad de que ambos tanques estén llenos a menos de la mitad, es decir, P(X \le 0.5, Y \le 0.5).")
print("-" * 50)
print(f"a) Función Acumulada F(x, y): 0.5 * xy * (x² + y²)")
print(f"\nb) Probabilidad P(X ≤ 0.5, Y ≤ 0.5):")
print(f"   Resultado Analítico: {prob_punto:.4f}")
print(f"   Resultado Numérico:  {prob_num:.4f}")
print(f"   En porcentaje:       {prob_punto*100:.2f}%")
print("-" * 30)

# --- PARTE 3: GRÁFICAS ---
x = np.linspace(0, 1, 50)
y = np.linspace(0, 1, 50)
X, Y = np.meshgrid(x, y)

# Calcular Z para densidad y acumulada
Z_dens = 1.5 * (X**2 + Y**2)
Z_acum = 0.5 * X * Y * (X**2 + Y**2)

fig = plt.figure(figsize=(15, 6))

# Gráfica 1: Densidad f(x, y)
ax1 = fig.add_subplot(121, projection='3d')
surf1 = ax1.plot_surface(X, Y, Z_dens, cmap='viridis', alpha=0.8)
ax1.set_title('Función de Densidad f(x, y)')
ax1.set_xlabel('Tanque X')
ax1.set_ylabel('Tanque Y')
plt.colorbar(surf1, ax=ax1, shrink=0.5, aspect=5)

# Gráfica 2: Acumulada F(x, y)
ax2 = fig.add_subplot(122, projection='3d')
surf2 = ax2.plot_surface(X, Y, Z_acum, cmap='magma', alpha=0.8)
# Resaltar el punto (0.5, 0.5)
ax2.scatter(0.5, 0.5, prob_punto, color='red', s=50, label=f'F(0.5,0.5)={prob_punto}')
ax2.set_title('Función Acumulada F(x, y)')
ax2.set_xlabel('Tanque X')
ax2.set_ylabel('Tanque Y')
ax2.legend()

plt.tight_layout()
plt.show()