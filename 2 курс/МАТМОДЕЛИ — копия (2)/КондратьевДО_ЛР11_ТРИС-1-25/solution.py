import numpy as np
from scipy.optimize import linprog

# Функция для вывода симплекс-таблицы
def print_table(T, r_names, c_names, title):
    print(f"\n{title}")
    print(f"{'Базис':<8}" + "".join([f"{c:>10}" for c in c_names]))
    for r_name, row in zip(r_names, T):
        print(f"{r_name:<8}" + "".join([f"{val:10.3f}" for val in row]))

# Функция для преобразования
def pivot_step(T, r_names, c_names, p_row, p_col):
    T_new = np.zeros_like(T, dtype=float)
    piv = T[p_row, p_col]
    # Пересчет разрешающего элемента
    T_new[p_row, p_col] = 1.0 / piv
    # Пересчет разрешающей строки
    for j in range(T.shape[1]):
        if j != p_col:
            T_new[p_row, j] = T[p_row, j] / piv
    # Пересчет разрешающего столбца
    for i in range(T.shape[0]):
        if i != p_row:
            T_new[i, p_col] = -T[i, p_col] / piv
    # Пересчет остальных элементов
    for i in range(T.shape[0]):
        for j in range(T.shape[1]):
            if i != p_row and j != p_col:
                T_new[i, j] = T[i, j] - (T[i, p_col] * T[p_row, j]) / piv
    # Обмен имен базисной и свободной переменных
    r_new = r_names.copy()
    c_new = c_names.copy()
    r_new[p_row], c_new[p_col] = c_names[p_col], r_names[p_row]
    return T_new, r_new, c_new

def solve_simplex(mode='max'):
    # Канонический вид:
    # 6*x1 + 4*x2 + x3 = 18  => x3 = 18 - 6*x1 - 4*x2
    # 2*x2 - x4 = 1          => x4 = -1 + 0*x1 + 2*x2
    # 2*x1 + x2 - x5 = 5     => x5 = -5 + 2*x1 + 1*x2
    # z = 3*x1 + 2*x2        => z = 0 - (-3*x1 - 2*x2)
    T = np.array([
        [18.0,  6.0,  4.0],
        [-1.0,  0.0, -2.0],
        [-5.0, -2.0, -1.0],
        [ 0.0, -3.0, -2.0]
    ])
    r_names = ['x3', 'x4', 'x5', 'Z ']
    c_names = ['Св.член', 'x1', 'x2']
    step = 0
    print(f"\n================ ПОИСК {mode.upper()} ================")
    print_table(T, r_names, c_names, f"Итерация {step} (начальная)")
    
    while True:
        b = T[:-1, 0]
        # (1) Избавляемся от отрицательных свободных членов
        if np.any(b < -1e-9):
            neg_rows = np.where(b < -1e-9)[0]
            best_val = 0
            p_col = -1
            for r in neg_rows:
                for c in range(1, T.shape[1]):
                    if T[r, c] < best_val:
                        best_val = T[r, c]
                        p_col = c
            if p_col == -1:
                print("Ограничения несовместны!")
                return
            ratios = []
            for r in range(len(b)):
                if T[r, p_col] != 0 and (b[r] / T[r, p_col]) >= 0:
                    ratios.append((b[r] / T[r, p_col], r))
            p_row = min(ratios)[1]
        else:
            # (2) Проверяем на оптимальность допустимое решение
            z_row = T[-1, 1:]
            if mode == 'max':
                bad_cols = np.where(z_row < -1e-9)[0] + 1
            else:
                bad_cols = np.where(z_row > 1e-9)[0] + 1
            if len(bad_cols) == 0:
                print(f"\nОптимальное решение ({mode}) найдено!")
                break
            p_col = bad_cols[0]
            ratios = []
            for r in range(len(b)):
                if T[r, p_col] > 1e-9:
                    ratios.append((b[r] / T[r, p_col], r))
            if not ratios:
                print("Целевая функция не ограничена!")
                return
            p_row = min(ratios)[1]
            
        step += 1
        T, r_names, c_names = pivot_step(T, r_names, c_names, p_row, p_col)
        print_table(T, r_names, c_names, f"Итерация {step} (в базис: {r_names[p_row]}, из базиса: {c_names[p_col]})")

    sol = {f'x{i}': 0.0 for i in range(1, 6)}
    for r_name, val in zip(r_names[:-1], T[:-1, 0]):
        sol[r_name.strip()] = val
    print(f"Результат ({mode}): Z_{mode} = {T[-1, 0]:.4f}")
    print(f"X* = ({sol['x1']:.4f}; {sol['x2']:.4f}; {sol['x3']:.4f}; {sol['x4']:.4f}; {sol['x5']:.4f})")

# Запуск решения для максимума и минимума
solve_simplex('max')
solve_simplex('min')

# Проверка встроенной функцией linprog из SciPy
A_ub = [
    [ 6,  4],
    [ 0, -2],
    [-2, -1]
]
b_ub = [18, -1, -5]
bounds = [(0, None), (0, None)]

res_min = linprog([3, 2], A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
res_max = linprog([-3, -2], A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

print("\n================ ПРОВЕРКА (SCIPY LINPROG) ================")
print(f"Максимум: Z_max = {-res_max.fun:.4f}, x1 = {res_max.x[0]:.4f}, x2 = {res_max.x[1]:.4f}")
print(f"Минимум:  Z_min = {res_min.fun:.4f}, x1 = {res_min.x[0]:.4f}, x2 = {res_min.x[1]:.4f}")

