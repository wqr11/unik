import numpy as np
from scipy.optimize import linprog

# Исходные коэффициенты целевой функции Z = 3*x1 + 2*x2 -> max
c = np.array([3, 2], dtype=float)

# Матрица ограничений после приведения всех неравенств к виду <=
A = np.array([
    [6, 4],
    [0, -2],
    [-2, -1]
], dtype=float)

# Вектор правых частей ограничений
b = np.array([18, -1, -5], dtype=float)

# Формируем расширенную матрицу A_ext и транспонируем ее для ДЗЛП
A_ext = np.vstack((np.column_stack((A, b)), np.append(c, 0)))
A_T = A_ext.T

print("1. Расширенная матрица исходной задачи (A_ext):")
print(A_ext)
print("\n2. Транспонированная матрица для двойственной задачи (A_T):")
print(A_T)

# Решаем прямую задачу на максимум (передаем -c в функцию минимизации)
res_p = linprog(-c, A_ub=A, b_ub=b, bounds=(0, None), method='highs')
z_max = -res_p.fun

print("\n3. Решение прямой задачи (на максимум):")
print(f"x1 = {res_p.x[0]:.4f}, x2 = {res_p.x[1]:.4f}")
print(f"Z_max = {z_max:.4f}")

# Решаем двойственную задачу на минимум (ограничения >= переводим в <= умножением на -1)
res_d = linprog(b, A_ub=-A.T, b_ub=-c, bounds=(0, None), method='highs')
f_min = res_d.fun

print("\n4. Решение двойственной задачи (на минимум):")
print(f"y1 = {res_d.x[0]:.4f}, y2 = {res_d.x[1]:.4f}, y3 = {res_d.x[2]:.4f}")
print(f"F_min = {f_min:.4f}")

# Проверка первой и второй теорем двойственности
slacks = np.abs(b - A @ res_p.x)

print("\n5. Проверка теорем двойственности:")
print(f"1-я теорема: |Z_max - F_min| = {abs(z_max - f_min):.2e}")
print("2-я теорема (дополняющая нежесткость):")
for i in range(len(b)):
    prod = slacks[i] * res_d.x[i]
    print(f"Ограничение {i+1}: невязка s_{i+1} = {slacks[i]:.4f}, оценка y_{i+1} = {res_d.x[i]:.4f}, произведение = {prod:.2e}")
