import numpy as np

def solve_transport_potentials(supply, demand, cost_matrix):
    a = np.array(supply, dtype=float)
    b = np.array(demand, dtype=float)
    c = np.array(cost_matrix, dtype=float)
    
    # Балансировка открытой задачи
    if np.sum(a) > np.sum(b):
        diff = np.sum(a) - np.sum(b)
        b = np.append(b, diff)
        c = np.hstack((c, np.zeros((c.shape[0], 1))))
    elif np.sum(a) < np.sum(b):
        diff = np.sum(b) - np.sum(a)
        a = np.append(a, diff)
        c = np.vstack((c, np.zeros((1, c.shape[1]))))
        
    m, n = c.shape
    x = np.zeros((m, n))
    basis = np.zeros((m, n), dtype=bool)
    
    # Метод минимальной стоимости для опорного плана
    rem_a = a.copy()
    rem_b = b.copy()
    active_r = np.ones(m, dtype=bool)
    active_c = np.ones(n, dtype=bool)
    
    while np.any(active_r) and np.any(active_c):
        min_val = np.inf
        best_i, best_j = -1, -1
        for i in range(m):
            if not active_r[i]:
                continue
            for j in range(n):
                if not active_c[j]:
                    continue
                if c[i, j] < min_val:
                    min_val = c[i, j]
                    best_i, best_j = i, j
        qty = min(rem_a[best_i], rem_b[best_j])
        x[best_i, best_j] = qty
        basis[best_i, best_j] = True
        rem_a[best_i] -= qty
        rem_b[best_j] -= qty
        if np.isclose(rem_a[best_i], 0) and np.sum(active_r) > 1:
            active_r[best_i] = False
        elif np.isclose(rem_b[best_j], 0) and np.sum(active_c) > 1:
            active_c[best_j] = False
        else:
            if np.isclose(rem_a[best_i], 0):
                active_r[best_i] = False
            if np.isclose(rem_b[best_j], 0):
                active_c[best_j] = False

    # Поиск замкнутого цикла для пересчета поставок
    def find_cycle(start_i, start_j, current_basis):
        temp_b = current_basis.copy()
        temp_b[start_i, start_j] = True
        
        def dfs(path, move_row):
            r, col = path[-1]
            if len(path) >= 4 and r == start_i and col == start_j:
                return path[:-1]
            if move_row:
                for next_c in range(n):
                    if next_c != col and temp_b[r, next_c]:
                        if (r, next_c) == (start_i, start_j) and len(path) >= 4:
                            return path
                        if (r, next_c) not in path:
                            res = dfs(path + [(r, next_c)], False)
                            if res is not None:
                                return res
            else:
                for next_r in range(m):
                    if next_r != r and temp_b[next_r, col]:
                        if (next_r, col) == (start_i, start_j) and len(path) >= 4:
                            return path
                        if (next_r, col) not in path:
                            res = dfs(path + [(next_r, col)], True)
                            if res is not None:
                                return res
            return None
        return dfs([(start_i, start_j)], True)

    # Устранение вырожденности
    while np.sum(basis) < m + n - 1:
        added = False
        order = np.argsort(c, axis=None)
        for idx in order:
            i, j = divmod(idx, n)
            if not basis[i, j] and find_cycle(i, j, basis) is None:
                basis[i, j] = True
                added = True
                break
        if not added:
            break

    init_cost = np.sum(x * c)
    
    # Итерации метода потенциалов
    while True:
        u = np.full(m, np.nan)
        v = np.full(n, np.nan)
        u[0] = 0.0
        while np.any(np.isnan(u)) or np.any(np.isnan(v)):
            for i in range(m):
                for j in range(n):
                    if basis[i, j]:
                        if not np.isnan(u[i]) and np.isnan(v[j]):
                            v[j] = c[i, j] - u[i]
                        elif np.isnan(u[i]) and not np.isnan(v[j]):
                            u[i] = c[i, j] - v[j]
                            
        min_s = 0.0
        enter_i, enter_j = -1, -1
        for i in range(m):
            for j in range(n):
                if not basis[i, j]:
                    s_ij = c[i, j] - (u[i] + v[j])
                    if s_ij < min_s - 1e-9:
                        min_s = s_ij
                        enter_i, enter_j = i, j
                        
        if enter_i == -1:
            break
            
        cycle = find_cycle(enter_i, enter_j, basis)
        minus_cells = cycle[1::2]
        theta = min(x[r, col] for r, col in minus_cells)
        
        for k, (r, col) in enumerate(cycle):
            if k % 2 == 0:
                x[r, col] += theta
            else:
                x[r, col] -= theta
                
        basis[enter_i, enter_j] = True
        for r, col in minus_cells:
            if np.isclose(x[r, col], 0):
                x[r, col] = 0.0
                basis[r, col] = False
                break
                
    return init_cost, x, np.sum(x * c)

# Исходные данные Задачи 2 (для Варианта 13: a=16, b=18, c=16, d=14, e=12, f=15)
a2 = [30, 50, 45]
b2 = [40, 25, 35, 40]
c2 = [
    [12, 16, 14, 16],
    [18, 20, 18, 17],
    [19, 14, 16, 12]
]

init_z2, opt_x2, opt_z2 = solve_transport_potentials(a2, b2, c2)
print("=== ЗАДАЧА 2 ===")
print("Стоимость опорного плана (метод мин. стоимости):", init_z2)
print("Оптимальный план перевозок X*:")
print(opt_x2)
print("Минимальные затраты Z_min:", opt_z2)
