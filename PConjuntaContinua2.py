import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import dblquad

# --- PARTE 1: DEFINICIÓN Y VERIFICACIÓN ---
def f_densidad(y, x):
    return 4 * x * y if (0 < x < 1 and 0 < y < 1) else 0

# Verificación de la integral doble = 1
area_total, _ = dblquad(f_densidad, 0, 1, lambda x: 0, lambda x: 1)

def F_acumulada(x, y):
    if 0 <= x <= 1 and 0 <= y <= 1:
        return (x**2) * (y**2)
    return 1.0 if (x > 1 and y > 1) else 0

# Probabilidad solicitada: P(X < 0.5, Y < 0.75)
prob_resultado = F_acumulada(0.5, 0.75)

print("-" * 50)
print("PROBLEMA: Tiempo de Reacción: En un experimento psicológico, se mide el tiempo de reacción ante un estímulo visual (X) y uno auditivo (Y). La densidad conjunta es f(x, y) = 4xy para 0 < x < 1 y 0 < y < 1.Verifica que la integral doble sobre todo el rango sea igual a 1.Obtén la función acumulativa F(x, y) y úsala para encontrar la probabilidad de que X < 0.5 e Y < 0.75.")
print("-" * 50)
print(f"a) Verificación: ∫∫ 4xy dx dy = {area_total:.1f}")
print(f"b) Función Acumulada: F(x, y) = x²y²")
print(f"   P(X < 0.5, Y < 0.75) = F(0.5, 0.75) = (0.5)² * (0.75)²")
print(f"   Resultado: {prob_resultado:.4f} ({prob_resultado*100:.2f}%)")
print("-" * 30)

# --- PARTE 2: GRÁFICAS ---
x = np.linspace(0, 1, 100)
y = np.linspace(0, 1, 100)
X, Y = np.meshgrid(x, y)
Z_dens = 4 * X * Y
Z_acum = (X**2) * (Y**2)

fig = plt.figure(figsize=(15, 6))

# Gráfica 1: Superficie de Densidad
ax1 = fig.add_subplot(121, projection='3d')
surf1 = ax1.plot_surface(X, Y, Z_dens, cmap='viridis', alpha=0.8)
ax1.set_title('Densidad Conjunta f(x, y) = 4xy')
ax1.set_xlabel('Tiempo Visual (X)')
ax1.set_ylabel('Tiempo Auditivo (Y)')

# Gráfica 2: Superficie Acumulada con punto de interés
ax2 = fig.add_subplot(122, projection='3d')
surf2 = ax2.plot_surface(X, Y, Z_acum, cmap='plasma', alpha=0.8)
ax2.scatter(0.5, 0.75, prob_resultado, color='red', s=100, label=f'Prob = {prob_resultado:.4f}')
ax2.set_title('Acumulada Conjunta F(x, y) = x²y²')
ax2.set_xlabel('X')
ax2.set_ylabel('Y')
ax2.legend()

plt.tight_layout()
plt.show()