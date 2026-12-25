import numpy as np

# Целевая функция и ее градиент
def f(x):
    return x[0]**2 + 16 * x[1]**2

def grad_f(x):
    return np.array([2 * x[0], 32 * x[1]], dtype=float)

# Реализация метода градиента с дроблением шага
def gradient_descent(func, grad, x0, h=0.05, t=2.0, eps=0.001, max_iter=1000):
    xk = np.array(x0, dtype=float)
    G = func(xk)
    for k in range(1, max_iter + 1):
        g = grad(xk)
        if np.linalg.norm(g) < eps:
            return xk, G, k - 1
        while True:
            x_next = xk - h * g
            Y = func(x_next)
            if Y <= G:
                break
            h = h / t
        if abs(Y - G) < eps and np.linalg.norm(x_next - xk) < eps:
            return x_next, Y, k
        xk = x_next
        G = Y
    return xk, G, max_iter

# Запуск и вывод результатов
x_opt, f_opt, iters = gradient_descent(f, grad_f, [2.0, 2.0], h=0.05, t=2.0, eps=0.001)
print("=== Метод градиента ===")
print(f"Количество итераций: {iters}")
print(f"Точка минимума: x1 = {x_opt[0]:.6f}, x2 = {x_opt[1]:.6f}")
print(f"Значение функции: f(x) = {f_opt:.6f}")
