import numpy as np

# Правая часть уравнения а) варианта 13 (строка 13, 18)
def f_a(x, y):
    return x + np.sin(y / 7.0)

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

# Начальные условия и параметры для уравнения а)
x0_a = 0.6
y0_a = 0.5
h = 0.1
n = 15

# Вычисление решений
xa_e, ya_e = euler(f_a, x0_a, y0_a, h, n)
xa_r, ya_r = rk4(f_a, x0_a, y0_a, h, n)

# Вывод таблицы результатов для уравнения а)
print("Уравнение а): Вариант 13 (13, 18)")
print(f"{'i':>3} | {'x':>5} | {'y_Euler':>10} | {'y_RK4':>10} | {'|diff|':>10}")
print("-" * 48)
for i in range(n + 1):
    diff = abs(ya_e[i] - ya_r[i])
    print(f"{i:3d} | {xa_e[i]:5.1f} | {ya_e[i]:10.6f} | {ya_r[i]:10.6f} | {diff:10.6f}")
