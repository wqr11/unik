import math

# Исходные функции
def fa(x):
    return x * math.log(x + 1, 3) - 2

def fb(x):
    return ((x - 1) ** 2) * math.log10(x + 11) - 1

# Метод половинного деления (бисекции) с выводом шагов
def solve_bisection(f, a, b, eps=1e-4, name=""):
    print(f"\n--- Метод бисекции: {name} на отрезке [{a}; {b}] ---")
    step = 0
    while True:
        x = (a + b) / 2.0
        step += 1
        fx = f(x)
        print(f"Итерация {step:2d}: x = {x:.6f}, f(x) = {fx:.6f}, интервал [{a:.6f}; {b:.6f}]")
        if abs(fx) < eps or abs(b - a) < eps:
            print(f"ИТОГ: корень x = {x:.6f}, проверка f(x) = {fx:.6e}")
            break
        if f(a) * fx < 0:
            b = x
        else:
            a = x

# Запуск для уравнения а)
solve_bisection(fa, -0.95, -0.9, name="Уравнение а), корень 1")
solve_bisection(fa, 1.4, 2.4, name="Уравнение а), корень 2")

# Запуск для уравнения б)
solve_bisection(fb, -10.1, -9.8, name="Уравнение б), корень 1")
solve_bisection(fb, 0.0, 0.5, name="Уравнение б), корень 2")
solve_bisection(fb, 1.5, 2.0, name="Уравнение б), корень 3")
