import numpy as np
import matplotlib.pyplot as plt

# Табличные данные для интерполяции (левая часть табл. 4.13)
T = np.array([100.0, 120.0, 140.0, 160.0, 180.0])
P = np.array([101.33, 198.54, 361.36, 618.04, 1002.7])
T_target = 164.0

# Функция построения таблицы конечных разностей и расчета по 1-й и 2-й формулам Ньютона
def newton_interpolation(x_nodes, y_nodes, x_val):
    n_pts = len(y_nodes)
    h = x_nodes[1] - x_nodes[0]
    diff = np.zeros((n_pts, n_pts))
    diff[:, 0] = y_nodes
    for j in range(1, n_pts):
        for i in range(n_pts - j):
            diff[i, j] = diff[i + 1, j - 1] - diff[i, j - 1]
    
    # Первая формула Ньютона (вперед)
    q1 = (x_val - x_nodes[0]) / h
    res1 = diff[0, 0]
    term1 = 1.0
    fact = 1.0
    for j in range(1, n_pts):
        term1 *= (q1 - j + 1)
        fact *= j
        res1 += (term1 / fact) * diff[0, j]
        
    # Вторая формула Ньютона (назад)
    q2 = (x_val - x_nodes[-1]) / h
    res2 = diff[-1, 0]
    term2 = 1.0
    fact = 1.0
    for j in range(1, n_pts):
        term2 *= (q2 + j - 1)
        fact *= j
        res2 += (term2 / fact) * diff[n_pts - 1 - j, j]
        
    return res1, res2, diff

# Функция интерполяции многочленом Лагранжа
def lagrange_interpolation(x_nodes, y_nodes, x_val):
    n_pts = len(x_nodes)
    total = 0.0
    for i in range(n_pts):
        basis = 1.0
        for j in range(n_pts):
            if i != j:
                basis *= (x_val - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        total += y_nodes[i] * basis
    return total

p_newt1, p_newt2, diff_table = newton_interpolation(T, P, T_target)
p_lagr = lagrange_interpolation(T, P, T_target)

print("=== Таблица конечных разностей ===")
print(np.round(diff_table, 3))
print("\n=== Результаты интерполяции для T = 164 C (Вариант 13) ===")
print(f"1-я формула Ньютона: P(164) = {p_newt1:.3f} кПа (3 знач. цифры: {p_newt1:.0f} кПа)")
print(f"2-я формула Ньютона: P(164) = {p_newt2:.3f} кПа (3 знач. цифры: {p_newt2:.0f} кПа)")
print(f"Полином Лагранжа (n=4): P(164) = {p_lagr:.3f} кПа (3 знач. цифры: {p_lagr:.0f} кПа)")

# Построение графика интерполяционной кривой
T_dense = np.linspace(100, 180, 200)
P_dense = [lagrange_interpolation(T, P, val) for val in T_dense]

plt.figure(figsize=(8, 5))
plt.plot(T_dense, P_dense, color='blue', label='Интерполяционный полином (n=4)')
plt.scatter(T, P, color='black', zorder=5, label='Узловые точки')
plt.scatter([T_target], [p_lagr], color='red', s=80, zorder=6, label=f'Точка T=164 C (P={p_lagr:.1f} кПа)')
plt.title('Шаг 4. Интерполяция зависимости P(T)')
plt.xlabel('Температура T, °C')
plt.ylabel('Давление P, кПа')
plt.grid(True)
plt.legend()
plt.show()