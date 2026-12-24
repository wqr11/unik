import numpy as np

# Исходная матрица коэффициентов A и вектор свободных членов b для варианта 13
A = np.array([
    [7.3, 12.4, -3.8, -14.1],
    [9.7, -7.7, 2.5, 6.6],
    [9.6, 6.6, 14.4, -8.7],
    [7.5, 13.3, -8.3, 3.7]
], dtype=float)

b = np.array([6.8, -7.7, 8.0, 9.0], dtype=float)

def gauss_method(A_in, b_in):
    n = len(b_in)
    # Формируем расширенную матрицу системы
    M = np.hstack((A_in.copy(), b_in.reshape(-1, 1)))
    print("Исходная расширенная матрица:")
    print(np.round(M, 4))
    
    # Прямой ход метода Гаусса
    for k in range(n - 1):
        # Выбор главного элемента по столбцу для устойчивости вычислений
        max_row = np.argmax(np.abs(M[k:, k])) + k
        if max_row != k:
            M[[k, max_row]] = M[[max_row, k]]
        for i in range(k + 1, n):
            c = M[i, k] / M[k, k]
            M[i, k:] = M[i, k:] - c * M[k, k:]
        print(f"\nЭтап прямого хода k = {k + 1} (точность 4 знака):")
        print(np.round(M, 4))
        
    # Обратный ход метода Гаусса
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        s = np.dot(M[i, i + 1:n], x[i + 1:n])
        x[i] = (M[i, n] - s) / M[i, i]
        
    return x

x_gauss = gauss_method(A, b)

print("\nКорни системы методом Гаусса (5 знаков после запятой):")
for idx, val in enumerate(x_gauss):
    print(f"x{idx + 1} = {val:.5f}")

# Проверка решения подстановкой в исходную систему
residual = np.dot(A, x_gauss) - b
print("\nПроверка (вектор невязки A*x - b):")
print(np.round(residual, 8))
