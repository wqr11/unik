import numpy as np
from scipy.optimize import minimize_scalar

# Целевая функция варианта 13
def f(x):
    return x[0]**2 + 16 * x[1]**2

# Реализация метода Гаусса-Зейделя (покоординатного спуска)
def gauss_seidel(func, x0, eps=0.001, max_iter=100):
    x = np.array(x0, dtype=float)
    f_prev = func(x)
    for k in range(1, max_iter + 1):
        for i in range(len(x)):
            # Одномерная функция по i-й координате
            def f_1d(val):
                x_temp = x.copy()
                x_temp[i] = val
                return func(x_temp)
            res = minimize_scalar(f_1d)
            x[i] = res.x
        f_curr = func(x)
        if abs(f_curr - f_prev) < eps:
            return x, f_curr, k
        f_prev = f_curr
    return x, f_prev, max_iter

# Запуск и вывод результатов
x_opt, f_opt, cycles = gauss_seidel(f, [2.0, 2.0], eps=0.001)
print("=== Метод Гаусса-Зейделя ===")
print(f"Количество циклов: {cycles}")
print(f"Точка минимума: x1 = {x_opt[0]:.6f}, x2 = {x_opt[1]:.6f}")
print(f"Значение функции: f(x) = {f_opt:.6f}")
