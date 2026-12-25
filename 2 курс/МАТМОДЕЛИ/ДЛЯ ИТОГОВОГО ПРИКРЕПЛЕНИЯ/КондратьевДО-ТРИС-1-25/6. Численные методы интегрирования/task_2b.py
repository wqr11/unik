import math
from scipy import integrate

# Подынтегральная функция для задания 2б (вариант 13)
def f2b(x):
    return math.sqrt(1 - 0.1 * (math.sin(x)**2))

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

# Пределы интегрирования [0; pi/2] и четное число разбиений n = 20
a2b, b2b, n2b = 0.0, math.pi / 2, 20
exact2b, _ = integrate.quad(f2b, a2b, b2b)
res2b = integrate_all(f2b, a2b, b2b, n2b)

print(f"--- Задание 2б (Вариант 13, n = {n2b}) ---")
print(f"Эталонное значение (quad): {exact2b:.8f}\n")
for name, val in res2b.items():
    err = abs(exact2b - val)
    print(f"{name:24s}: {val:.8f} | Погрешность: {err:.2e}")
