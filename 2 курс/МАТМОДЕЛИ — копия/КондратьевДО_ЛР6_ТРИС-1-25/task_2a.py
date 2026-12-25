import math
from scipy import integrate

# Подынтегральная функция для задания 2а (вариант 13)
def f2a(x):
    return math.sin(0.2 * x - 3) / (x**2 + 1)

# Универсальная функция расчета интеграла пятью методами
def integrate_all(f, a, b, n):
    h = (b - a) / n
    i_left = h * sum(f(a + i * h) for i in range(n))
    i_right = h * sum(f(a + (i + 1) * h) for i in range(n))
    i_mid = h * sum(f(a + (i + 0.5) * h) for i in range(n))
    i_trap = h * (0.5 * (f(a) + f(b)) + sum(f(a + i * h) for i in range(1, n)))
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

# Пределы интегрирования [3; 4] и четное число разбиений n = 20
a2a, b2a, n2a = 3.0, 4.0, 20
exact2a, _ = integrate.quad(f2a, a2a, b2a)
res2a = integrate_all(f2a, a2a, b2a, n2a)

print(f"--- Задание 2а (Вариант 13, n = {n2a}) ---")
print(f"Эталонное значение (quad): {exact2a:.8f}\n")
for name, val in res2a.items():
    err = abs(exact2a - val)
    print(f"{name:24s}: {val:.8f} | Погрешность: {err:.2e}")

