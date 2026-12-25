# Метод сканирования с переменным шагом (вариант 12)
def f(x):
    return 0.1 * x**3 - 2 * x**2 + 10 * x

a, b = 2.0, 4.0
eps = 0.01
n = 10
evals = 0

while True:
    h = (b - a) / n
    x_opt = a
    f_max = f(a)
    evals += 1
    for i in range(1, n + 1):
        x_curr = a + i * h
        y_curr = f(x_curr)
        evals += 1
        if y_curr > f_max:
            f_max = y_curr
            x_opt = x_curr
    if h <= eps:
        break
    a = max(2.0, x_opt - h)
    b = min(4.0, x_opt + h)

print(f"Метод сканирования: x_max = {x_opt:.4f}, f(x_max) = {f_max:.4f}, вычислений = {evals}")
