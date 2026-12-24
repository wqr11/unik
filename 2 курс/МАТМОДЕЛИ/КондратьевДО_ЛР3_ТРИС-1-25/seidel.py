import numpy as np

# Исходные данные варианта 13
A = np.array([
    [7.3, 12.4, -3.8, -14.1],
    [9.7, -7.7, 2.5, 6.6],
    [9.6, 6.6, 14.4, -8.7],
    [7.5, 13.3, -8.3, 3.7]
], dtype=float)

b = np.array([6.8, -7.7, 8.0, 9.0], dtype=float)

def check_dominance(mat):
    n = len(mat)
    is_dom = True
    for i in range(n):
        diag = abs(mat[i, i])
        off_diag_sum = np.sum(np.abs(mat[i, :])) - diag
        print(f"Строка {i + 1}: |a[{i+1},{i+1}]| = {diag:.1f}, сумма остальных = {off_diag_sum:.1f}")
        if diag <= off_diag_sum:
            is_dom = False
    return is_dom

print("Проверка исходной матрицы на диагональное преобладание:")
check_dominance(A)

# Линейные комбинации уравнений для обеспечения строгого диагонального преобладания:
# 1-е уравнение: ур.1 + ур.2
# 2-е уравнение: ур.4 - ур.2
# 3-е уравнение: ур.4 - ур.3
# 4-е уравнение: ур.4 - ур.1
A_dom = np.array([
    A[0] + A[1],
    A[3] - A[1],
    A[3] - A[2],
    A[3] - A[0]
], dtype=float)

b_dom = np.array([
    b[0] + b[1],
    b[3] - b[1],
    b[3] - b[2],
    b[3] - b[0]
], dtype=float)

print("\nПроверка преобразованной матрицы на диагональное преобладание:")
check_dominance(A_dom)

# Решение методом Зейделя
eps = 0.00001
n = len(b_dom)
x_seidel = np.zeros(n)
iteration = 0

print("\nПромежуточные вычисления методом Зейделя:")
while True:
    iteration += 1
    x_old = x_seidel.copy()
    for i in range(n):
        s1 = sum(A_dom[i, j] * x_seidel[j] for j in range(i))
        s2 = sum(A_dom[i, j] * x_old[j] for j in range(i + 1, n))
        x_seidel[i] = (b_dom[i] - s1 - s2) / A_dom[i, i]
    diff = np.max(np.abs(x_seidel - x_old))
    print(f"Итерация {iteration:2d}: x = {np.round(x_seidel, 6)}, погрешность = {diff:.6f}")
    if diff < eps:
        break

print(f"\nРешение методом Зейделя получено за {iteration} итераций (точность {eps}):")
for idx, val in enumerate(x_seidel):
    print(f"x{idx + 1} = {val:.5f}")

# Проверка по исходной системе
check_orig = np.dot(A, x_seidel) - b
print("\nПроверка по исходной системе (A*x - b):")
print(np.round(check_orig, 6))