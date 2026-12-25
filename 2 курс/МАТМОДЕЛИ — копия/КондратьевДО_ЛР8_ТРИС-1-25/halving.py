# Метод дихотомии (вариант 12)
def f(x):
    return 0.1 * x**3 - 2 * x**2 + 10 * x

a, b = 2.0, 4.0
eps = 0.01
delta = 0.002
iters = 0
evals = 0

while (b - a) >= 2 * eps:
    x1 = (a + b) / 2 - delta
    x2 = (a + b) / 2 + delta
    f1, f2 = f(x1), f(x2)
    evals += 2
    if f1 < f2:
        a = x1
    else:
        b = x2
    iters += 1

x_opt = (a + b) / 2
f_max = f(x_opt)
print(f"Метод дихотомии: x_max = {x_opt:.4f}, f(x_max) = {f_max:.4f}, итераций = {iters}, вычислений = {evals}")
