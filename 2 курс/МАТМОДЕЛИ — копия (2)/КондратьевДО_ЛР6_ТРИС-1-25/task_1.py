import math

# Подынтегральная функция для задания 1 (вариант 3)
def f1(x):
    return x / (4 + x**4)

# Первообразная для точного вычисления по формуле Ньютона-Лейбница
def F1(x):
    return 0.25 * math.atan((x**2) / 2)

# Универсальная функция расчета интеграла пятью методами
def integrate_all(f, a, b, n):
    h = (b - a) / n
    # Метод левых прямоугольников
    i_left = h * sum(f(a + i * h) for i in range(n))
    # Метод правых прямоугольников
    i_right = h * sum(f(a + (i + 1) * h) for i in range(n))
    # Метод средних прямоугольников
    i_mid = h * sum(f(a + (i + 0.5) * h) for i in range(n))
    # Метод трапеций
    i_trap = h * (0.5 * (f(a) + f(b)) + sum(f(a + i * h) for i in range(1, n)))
    # Метод Симпсона
    s_odd = sum(f(a + i * h) for i in range(1, n, 2))
    s_even = sum(f(a + i * h) for i in range(2, n, 2))
    i_simp = (h / 3) * (f(a) + 4 * s_odd + 2 * s_even + f(b))
    return {
        "Левые прямоугольники": i_left,
        "Правые прямоугольники": i_right,
        "Средние прямоугольники": i_mid,
        "Метод трапеций": i_trap,
        "Метод Симпсона": i_simp
    }

# Исходные данные для варианта 3 (шаг h = 0.05 на [0, 0.9] -> n = 18)
a1, b1, h1 = 0.0, 0.9, 0.05
n1 = round((b1 - a1) / h1)
exact1 = F1(b1) - F1(a1)
res1 = integrate_all(f1, a1, b1, n1)

# Вывод результатов Шага 1
print(f"--- Задание 1 (Вариант 3, n = {n1}, h = {h1}) ---")
print(f"Точное значение: {exact1:.8f}\n")
for name, val in res1.items():
    err = abs(exact1 - val)
    print(f"{name:24s}: {val:.8f} | Погрешность: {err:.2e}")
    