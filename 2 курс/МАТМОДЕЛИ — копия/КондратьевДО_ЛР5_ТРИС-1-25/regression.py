import numpy as np
import matplotlib.pyplot as plt

# Исходные данные варианта 13
x = np.array([-14.6, -14.4, -14.3, -14.1, -13.9, -13.7, -13.5, -13.4, -13.3, -13.1, -13.0, -12.9, -12.7, -12.6])
y = np.array([11.9, 11.7, 11.5, 11.3, 11.1, 10.9, 10.8, 10.7, 10.5, 10.4, 10.2, 10.0, 9.9, 9.7])
n = len(x)

# Расчет коэффициентов и выравненных значений
a1 = (n * np.sum(x * y) - np.sum(x) * np.sum(y)) / (n * np.sum(x**2) - (np.sum(x))**2)
a0 = np.mean(y) - a1 * np.mean(x)
y_pred = a0 + a1 * x

# Расчет средних квадратических отклонений
s_res = np.sqrt(np.sum((y - y_pred)**2) / (n - 2))
s_x = np.sqrt(np.sum((x - np.mean(x))**2) / (n - 1))
s_y = np.sqrt(np.sum((y - np.mean(y))**2) / (n - 1))

# Расчет t-критериев Стьюдента и F-критерия Фишера
t_a1 = abs(a1) * s_x * np.sqrt(n - 1) / s_res
t_a0 = abs(a0) / (s_res * np.sqrt(1/n + (np.mean(x)**2) / np.sum((x - np.mean(x))**2)))
F_calc = (s_y**2) / (s_res**2)

# Табличные значения для alpha = 0.05 и k = n - 2 = 12
t_crit = 2.18
F_crit = 4.75

print("=== Оценка значимости (alpha = 0.05, k = 12) ===")
print(f"t_расч(a0) = {t_a0:.4f} (t_табл = {t_crit}) -> Значим: {t_a0 > t_crit}")
print(f"t_расч(a1) = {t_a1:.4f} (t_табл = {t_crit}) -> Значим: {t_a1 > t_crit}")
print(f"F_расч = {F_calc:.4f} (F_табл = {F_crit}) -> Уравнение значимо: {F_calc > F_crit}")

# Построение графика с линией регрессии
plt.figure(figsize=(8, 5))
plt.scatter(x, y, color='black', label='Опытные данные')
plt.plot(x, y_pred, color='red', linewidth=2, label=f'Линия регрессии: y = {a0:.3f} {a1:.3f}x')
plt.title('Шаг 3. Линейная регрессия (Вариант 13)')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.legend()
plt.show()
