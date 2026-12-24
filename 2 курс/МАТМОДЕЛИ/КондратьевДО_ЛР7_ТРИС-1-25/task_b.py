import numpy as np

# Правая часть уравнения б) варианта 13 (строка 13, 18)
def f_b(x, y):
    return 1.0 + (1.0 - x) * np.sin(x ** 2) - y ** 2

# Реализация метода Эйлера
def euler(f, x0, y0, h, n):
    x = np.zeros(n + 1)
    y = np.zeros(n + 1)
    x[0] = x0
    y[0] = y0
    for i in range(n):
        x[i + 1] = x[i] + h
        y[i + 1] = y[i] + h * f(x[i], y[i])
    return x, y

# Реализация метода Рунге-Кутта 4-го порядка
def rk4(f, x0, y0, h, n):
    x = np.zeros(n + 1)
    y = np.zeros(n + 1)
    x[0] = x0
    y[0] = y0
    for i in range(n):
        k0 = h * f(x[i], y[i])
        k1 = h * f(x[i] + h / 2, y[i] + k0 / 2)
        k2 = h * f(x[i] + h / 2, y[i] + k1 / 2)
        k3 = h * f(x[i] + h, y[i] + k2)
        x[i + 1] = x[i] + h
        y[i + 1] = y[i] + (k0 + 2 * k1 + 2 * k2 + k3) / 6.0
    return x, y

# Начальные условия и параметры для уравнения б)
x0_b = 0.0
y0_b = 0.0
h = 0.1
n = 15

# Вычисление решений
xb_e, yb_e = euler(f_b, x0_b, y0_b, h, n)
xb_r, yb_r = rk4(f_b, x0_b, y0_b, h, n)

# Вывод таблицы результатов для уравнения б)
print("Уравнение б): Вариант 13 (13, 18)")
print(f"{'i':>3} | {'x':>5} | {'y_Euler':>10} | {'y_RK4':>10} | {'|diff|':>10}")
print("-" * 48)
for i in range(n + 1):
    diff = abs(yb_e[i] - yb_r[i])
    print(f"{i:3d} | {xb_e[i]:5.1f} | {yb_e[i]:10.6f} | {yb_r[i]:10.6f} | {diff:10.6f}")
