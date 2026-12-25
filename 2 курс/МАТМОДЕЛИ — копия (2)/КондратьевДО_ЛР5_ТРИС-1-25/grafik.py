import numpy as np
import matplotlib.pyplot as plt

# Исходные данные варианта 13 для регрессии
x = np.array([-14.6, -14.4, -14.3, -14.1, -13.9, -13.7, -13.5, -13.4, -13.3, -13.1, -13.0, -12.9, -12.7, -12.6])
y = np.array([11.9, 11.7, 11.5, 11.3, 11.1, 10.9, 10.8, 10.7, 10.5, 10.4, 10.2, 10.0, 9.9, 9.7])

# Построение точечного графика исходных данных
plt.figure(figsize=(8, 5))
plt.scatter(x, y, color='black', label='Экспериментальные точки')
plt.title('Шаг 1. Исходные данные (Вариант 13)')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.legend()
plt.show()