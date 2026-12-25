import numpy as np
import matplotlib.pyplot as plt

# Определяем функции варианта 13
def fa(x):
    return x * np.log(x + 1) / np.log(3) - 2

def fb(x):
    return ((x - 1) ** 2) * np.log10(x + 11) - 1

# Формируем сетку значений для графиков
xa = np.linspace(-0.98, 3.0, 500)
xb = np.linspace(-10.5, 3.0, 500)

# Строим график уравнения а)
plt.figure(figsize=(8, 4))
plt.plot(xa, fa(xa), label='f_a(x) = x * log3(x + 1) - 2', color='blue')
plt.axhline(0, color='black', linewidth=1)
plt.axvline(0, color='black', linewidth=1)
plt.ylim(-3, 3)
plt.grid(True)
plt.title('График функции а) и интервалы изоляции: [-0.95; -0.9], [1.4; 2.4]')
plt.legend()
plt.show()

# Строим график уравнения б)
plt.figure(figsize=(8, 4))
plt.plot(xb, fb(xb), label='f_b(x) = (x - 1)^2 * lg(x + 11) - 1', color='green')
plt.axhline(0, color='black', linewidth=1)
plt.axvline(0, color='black', linewidth=1)
plt.ylim(-3, 5)
plt.grid(True)
plt.title('График функции б) и интервалы изоляции: [-10.1; -9.8], [0; 0.5], [1.5; 2.0]')
plt.legend()
plt.show()
