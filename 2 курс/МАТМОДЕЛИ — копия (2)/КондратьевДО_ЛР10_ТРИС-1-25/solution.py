import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import linprog

# Функция вычисления целевой функции z = 3*x1+ 2*x2
def target_func(x):
    return 3 * x[0] + 2 * x[1]

# ===== Вершины ОДР =====

# Вершина A (пересечение 2*x1 + x2 = 5 и 2*x2 = 1)
point_A = np.linalg.solve([[2, 1], [0, 2]], [5, 1])

# Вершина B (пересечение 6*x1 + 4*x2 = 18 и 2*x1 + x2 = 5)
point_B = np.linalg.solve([[6, 4], [2, 1]], [18, 5])

# Вершина C (пересечение 6*x1 + 4*x2 = 18 и 2*x2 = 1)
point_C = np.linalg.solve([[6, 4], [0, 2]], [18, 1])

# Выводим координаты вершин и значения функции в них
print("=== Результаты графического метода ===")
print(f"Точка A: ({point_A[0]:.4f}; {point_A[1]:.4f}) -> z(A) = {target_func(point_A):.4f}")
print(f"Точка B: ({point_B[0]:.4f}; {point_B[1]:.4f}) -> z(B) = {target_func(point_B):.4f}")
print(f"Точка C: ({point_C[0]:.4f}; {point_C[1]:.4f}) -> z(C) = {target_func(point_C):.4f}")

# Проверка решения встроенным методом linprog (приводим все ограничения к виду <=)
A_ub = [[6, 4], [0, -2], [-2, -1]]
b_ub = [18, -1, -5]
bounds = [(0, None), (0, None)]

res_min = linprog([3, 2], A_ub=A_ub, b_ub=b_ub, bounds=bounds)
res_max = linprog([-3, -2], A_ub=A_ub, b_ub=b_ub, bounds=bounds)

print("\n=== Проверка через scipy.optimize.linprog ===")
print(f"z_min = {res_min.fun:.4f} в точке ({res_min.x[0]:.4f}; {res_min.x[1]:.4f})")
print(f"z_max = {-res_max.fun:.4f} (достигается на всем отрезке BC)")

# 2. ПОСТРОЕНИЕ ИТОГОВОГО ГРАФИКА
x1 = np.linspace(-0.5, 4, 400)

# Граничные прямые
x2_1 = (18 - 6 * x1) / 4
x2_2 = np.full_like(x1, 0.5)
x2_3 = 5 - 2 * x1

# Линии уровня целевой функции
z_zero = (0 - 3 * x1) / 2
z_min_line = (7.75 - 3 * x1) / 2
z_max_line = (9.0 - 3 * x1) / 2

plt.figure(figsize=(8, 6))

# Строим граничные прямые и закрашиваем ОДР
plt.plot(x1, x2_1, label='6x1 + 4x2 = 18', color='blue')
plt.plot(x1, x2_2, label='2x2 = 1', color='green')
plt.plot(x1, x2_3, label='2x1 + x2 = 5', color='red')
plt.fill([point_A[0], point_B[0], point_C[0]], [point_A[1], point_B[1], point_C[1]], color='gray', alpha=0.3, label='ОДР (треугольник ABC)')

# Строим линии уровня и градиент
plt.plot(x1, z_zero, '--', color='black', label='z = 0 (начальная)')
plt.plot(x1, z_min_line, ':', color='purple', linewidth=2, label='z_min = 7.75 (точка A)')
plt.plot(x1, z_max_line, '-.', color='orange', linewidth=2, label='z_max = 9.0 (отрезок BC)')
plt.quiver(0, 0, 3, 2, angles='xy', scale_units='xy', scale=2, color='black', label='Градиент n(3, 2)')

# Отмечаем вершины на графике
plt.scatter([point_A[0], point_B[0], point_C[0]], [point_A[1], point_B[1], point_C[1]], color='black', zorder=5)
plt.text(2.25, 0.25, 'A(2.25; 0.5)', fontsize=10)
plt.text(1.05, 3.05, 'B(1; 3)', fontsize=10)
plt.text(2.7, 0.55, 'C(2.67; 0.5)', fontsize=10)

plt.xlim(-0.5, 4)
plt.ylim(-0.5, 4)
plt.axhline(0, color='black', linewidth=0.8)
plt.axvline(0, color='black', linewidth=0.8)
plt.xlabel('x1')
plt.ylabel('x2')
plt.title('Графическое решение задачи ЛП')
plt.grid(True)
plt.legend(loc='upper right')
plt.show()
