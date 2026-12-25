import numpy as np
import matplotlib.pyplot as plt

# Определение правых частей уравнений а) и б)
def f_a(x, y):
    return x + np.sin(y / 7.0)

def f_b(x, y):
    return 1.0 + (1.0 - x) * np.sin(x ** 2) - y ** 2

# Метод Эйлера
def euler(f, x0, y0, h, n):
    x = np.zeros(n + 1)
    y = np.zeros(n + 1)
    x[0], y[0] = x0, y0
    for i in range(n):
        x[i + 1] = x[i] + h
        y[i + 1] = y[i] + h * f(x[i], y[i])
    return x, y

# Метод Рунге-Кутта 4-го порядка
def rk4(f, x0, y0, h, n):
    x = np.zeros(n + 1)
    y = np.zeros(n + 1)
    x[0], y[0] = x0, y0
    for i in range(n):
        k0 = h * f(x[i], y[i])
        k1 = h * f(x[i] + h / 2, y[i] + k0 / 2)
        k2 = h * f(x[i] + h / 2, y[i] + k1 / 2)
        k3 = h * f(x[i] + h, y[i] + k2)
        x[i + 1] = x[i] + h
        y[i + 1] = y[i] + (k0 + 2 * k1 + 2 * k2 + k3) / 6.0
    return x, y

# Расчет данных для графиков
xa_e, ya_e = euler(f_a, 0.6, 0.5, 0.1, 15)
xa_r, ya_r = rk4(f_a, 0.6, 0.5, 0.1, 15)
xb_e, yb_e = euler(f_b, 0.0, 0.0, 0.1, 15)
xb_r, yb_r = rk4(f_b, 0.0, 0.0, 0.1, 15)

# Построение графиков решений обоих уравнений
plt.figure(figsize=(11, 4.5))

# График для уравнения а)
plt.subplot(1, 2, 1)
plt.plot(xa_e, ya_e, 'o--', label='Метод Эйлера')
plt.plot(xa_r, ya_r, 's-', label='Метод Рунге-Кутта 4')
plt.title('Уравнение а) (Вариант 13, 18)')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.legend()

# График для уравнения б)
plt.subplot(1, 2, 2)
plt.plot(xb_e, yb_e, 'o--', label='Метод Эйлера')
plt.plot(xb_r, yb_r, 's-', label='Метод Рунге-Кутта 4')
plt.title('Уравнение б) (Вариант 13, 18)')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()
