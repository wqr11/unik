# Метод Фибоначчи (вариант 12)
def f(x):
    return 0.1 * x**3 - 2 * x**2 + 10 * x

a, b = 2.0, 4.0
eps = 0.01

F = [1, 1]
while F[-1] < (b - a) / eps:
    F.append(F[-1] + F[-2])
N = len(F) - 1

x1 = a + (F[N - 2] / F[N]) * (b - a)
x2 = a + (F[N - 1] / F[N]) * (b - a)
f1, f2 = f(x1), f(x2)
evals = 2

for k in range(1, N - 1):
    if f1 < f2:
        a = x1
        x1, f1 = x2, f2
        x2 = a + (F[N - k - 1] / F[N - k]) * (b - a)
        f2 = f(x2)
    else:
        b = x2
        x2, f2 = x1, f1
        x1 = a + (F[N - k - 2] / F[N - k]) * (b - a)
        f1 = f(x1)
    evals += 1

x2 = x1 + eps / 10
f2 = f(x2)
evals += 1
if f1 < f2:
    a = x1
else:
    b = x2

x_opt = (a + b) / 2
f_max = f(x_opt)
print(f"Метод Фибоначчи: x_max = {x_opt:.4f}, f(x_max) = {f_max:.4f}, число N = {N}, вычислений = {evals}")
