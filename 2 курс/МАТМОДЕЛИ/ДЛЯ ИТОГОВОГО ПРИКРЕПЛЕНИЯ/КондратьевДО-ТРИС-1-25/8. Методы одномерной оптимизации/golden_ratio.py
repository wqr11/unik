# Метод золотого сечения (вариант 12)
import math

def f(x):
    return 0.1 * x**3 - 2 * x**2 + 10 * x

a, b = 2.0, 4.0
eps = 0.01
r1 = (3 - math.sqrt(5)) / 2
r2 = (math.sqrt(5) - 1) / 2

x1 = a + r1 * (b - a)
x2 = a + r2 * (b - a)
f1, f2 = f(x1), f(x2)
evals = 2
iters = 1

while (b - a) >= eps:
    if f1 < f2:
        a = x1
        x1, f1 = x2, f2
        x2 = a + r2 * (b - a)
        f2 = f(x2)
    else:
        b = x2
        x2, f2 = x1, f1
        x1 = a + r1 * (b - a)
        f1 = f(x1)
    evals += 1
    iters += 1

x_opt = (a + b) / 2
f_max = f(x_opt)
print(f"Метод золотого сечения: x_max = {x_opt:.4f}, f(x_max) = {f_max:.4f}, итераций = {iters}, вычислений = {evals}")
