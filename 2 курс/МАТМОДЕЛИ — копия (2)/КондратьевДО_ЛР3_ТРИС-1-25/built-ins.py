import numpy as np

# Исходные данные варианта 13
A = np.array([
    [7.3, 12.4, -3.8, -14.1],
    [9.7, -7.7, 2.5, 6.6],
    [9.6, 6.6, 14.4, -8.7],
    [7.5, 13.3, -8.3, 3.7]
], dtype=float)

b = np.array([6.8, -7.7, 8.0, 9.0], dtype=float)

# Метод Гаусса (краткий расчет для сравнения)
M = np.hstack((A.copy(), b.reshape(-1, 1)))
n = len(b)
for k in range(n - 1):
    max_row = np.argmax(np.abs(M[k:, k])) + k
    M[[k, max_row]] = M[[max_row, k]]
    for i in range(k + 1, n):
        M[i, k:] -= (M[i, k] / M[k, k]) * M[k, k:]
x_gauss = np.zeros(n)
for i in range(n - 1, -1, -1):
    x_gauss[i] = (M[i, n] - np.dot(M[i, i + 1:n], x_gauss[i + 1:n])) / M[i, i]

# Метод Зейделя (на преобразованной матрице)
A_dom = np.array([A[0] + A[1], A[3] - A[1], A[3] - A[2], A[3] - A[0]])
b_dom = np.array([b[0] + b[1], b[3] - b[1], b[3] - b[2], b[3] - b[0]])
x_seidel = np.zeros(n)
while True:
    x_old = x_seidel.copy()
    for i in range(n):
        s1 = sum(A_dom[i, j] * x_seidel[j] for j in range(i))
        s2 = sum(A_dom[i, j] * x_old[j] for j in range(i + 1, n))
        x_seidel[i] = (b_dom[i] - s1 - s2) / A_dom[i, i]
    if np.max(np.abs(x_seidel - x_old)) < 0.00001:
        break

# Встроенные методы пакета NumPy
x_builtin = np.linalg.solve(A, b)
x_inv = np.dot(np.linalg.inv(A), b)

print("Сравнение результатов решения СЛАУ (вариант 13):")
print(f"{'Неизв.':<7} | {'Метод Гаусса':<14} | {'Метод Зейделя':<14} | {'linalg.solve':<14} | {'inv(A)*b':<14}")
print("-" * 73)
for i in range(n):
    print(f"x{i+1:<6} | {x_gauss[i]:<14.6f} | {x_seidel[i]:<14.6f} | {x_builtin[i]:<14.6f} | {x_inv[i]:<14.6f}")
