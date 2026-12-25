import numpy as np
from scipy.optimize import minimize_scalar

# Целевая функция и ее градиент
def f(x):
    return x[0]**2 + 16 * x[1]**2

def grad_f(x):
    return np.array([2 * x[0], 32 * x[1]], dtype=float)

# Реализация метода наискорейшего спуска
def steepest_descent(func, grad, x0, eps=0.001, max_iter=1000):
    xk = np.array(x0, dtype=float)
    for k in range(1, max_iter + 1):
        g = grad(xk)
        if np.linalg.norm(g) < eps:
            return xk, func(xk), k - 1
        # Одномерная минимизация вдоль антиградиента для выбора шага h
        res = minimize_scalar(lambda h: func(xk - h * g), bounds=(0, 10), method='bounded')
        h_k = res.x
        x_next = xk - h_k * g
        if abs(func(x_next) - func(xk)) < eps and np.linalg.norm(x_next - xk) < eps:
            return x_next, func(x_next), k
        xk = x_next
    return xk, func(xk), max_iter

# Запуск и вывод результатов
x_opt, f_opt, iters = steepest_descent(f, grad_f, [2.0, 2.0], eps=0.001)
print("=== Метод наискорейшего спуска ===")
print(f"Количество итераций: {iters}")
print(f"Точка минимума: x1 = {x_opt[0]:.6f}, x2 = {x_opt[1]:.6f}")
print(f"Значение функции: f(x) = {f_opt:.8f}")
