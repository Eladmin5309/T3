import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

print("Uso de Dispositivos: En una oficina, se registra el número de laptops (X) y tablets (Y) que un empleado usa en un día. La función de masa conjunta está dada por f(x, y) = c(x + y) para x = 1, 2 e y = 1, 2.Encuentra el valor de la constante c para que la función sea válida (recuerda que \sum \sum f(x, y) = 1).Halla las distribuciones marginales de X y de Y.")

# --- PARTE 1: CÁLCULO DE LA CONSTANTE 'c' ---
# f(x, y) = c(x + y) para x in {1,2}, y in {1,2}
# Suma = c(1+1) + c(1+2) + c(2+1) + c(2+2) = 1
# Suma = c(2 + 3 + 3 + 4) = 12c = 1 => c = 1/12

c = 1/12
x_vals = [1, 2]
y_vals = [1, 2]

def f_conjunta(x, y):
    return c * (x + y)

print("-" * 50)
print("PROBLEMA: Uso de Dispositivos (Laptops X, Tablets Y)")
print("-" * 50)
print(f"a) Cálculo de la constante 'c':")
print(f"   ΣΣ c(x + y) = c(2+3+3+4) = 12c = 1")
print(f"   Valor de c = 1/12 ≈ {c:.4f}")
print("-" * 30)

# --- PARTE 2: DISTRIBUCIONES MARGINALES ---
# g(x) = Σ f(x, y) sobre y
# h(y) = Σ f(x, y) sobre x

marginal_x = {x: sum(f_conjunta(x, y) for y in y_vals) for x in x_vals}
marginal_y = {y: sum(f_conjunta(x, y) for x in x_vals) for y in y_vals}

print("b) Distribuciones Marginales:")
print(f"   g(x) [Laptops]: x=1: {marginal_x[1]:.3f} (5/12), x=2: {marginal_x[2]:.3f} (7/12)")
print(f"   h(y) [Tablets]: y=1: {marginal_y[1]:.3f} (5/12), y=2: {marginal_y[2]:.3f} (7/12)")
print("-" * 30)

# --- PARTE 3: GRÁFICAS ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Gráfica A: Distribución Conjunta (Barras)
pos = np.arange(4)
labels = ['(1,1)', '(1,2)', '(2,1)', '(2,2)']
probs = [f_conjunta(1,1), f_conjunta(1,2), f_conjunta(2,1), f_conjunta(2,2)]

ax1.bar(labels, probs, color='mediumpurple', edgecolor='black', alpha=0.7)
ax1.set_title('Distribución Conjunta f(x, y)')
ax1.set_xlabel('(Laptops, Tablets)')
ax1.set_ylabel('Probabilidad')
for i, v in enumerate(probs):
    ax1.text(i, v + 0.005, f"{v:.3f}", ha='center')

# Gráfica B: Comparativa de Marginales
width = 0.35
ax2.bar(np.array(x_vals) - width/2, marginal_x.values(), width, label='g(x) Laptops', color='skyblue')
ax2.bar(np.array(y_vals) + width/2, marginal_y.values(), width, label='h(y) Tablets', color='lightcoral')

ax2.set_title('Distribuciones Marginales')
ax2.set_xlabel('Cantidad de Dispositivos')
ax2.set_ylabel('Probabilidad')
ax2.set_xticks(x_vals)
ax2.legend()

plt.tight_layout()
plt.show()