import math

# Функции и их первые производные
def fa(x):
    return x * math.log(x + 1, 3) - 2

def dfa(x):
    return math.log(x + 1, 3) + x / ((x + 1) * math.log(3))

def fb(x):
    return ((x - 1) ** 2) * math.log10(x + 11) - 1

def dfb(x):
    return 2 * (x - 1) * math.log10(x + 11) + ((x - 1) ** 2) / ((x + 11) * math.log(10))

# Метод простой итерации с выводом всех шагов
def solve_simple_iteration(f, df, a, b, eps=1e-4, name=""):
    print(f"\n--- Метод простой итерации: {name} на отрезке [{a}; {b}] ---")
    xs = [a + i * (b - a) / 100.0 for i in range(101)]
    q_max = max(abs(df(val)) for val in xs)
    sign = 1.0 if df((a + b) / 2.0) > 0 else -1.0
    k = sign * (q_max / 2.0 + 0.1)
    x = a + 0.3 * (b - a)
    print(f"Подобранный коэффициент k = {k:.4f}, начальное приближение x0 = {x:.6f}")
    step = 0
    while True:
        x_next = x - f(x) / k
        step += 1
        diff = abs(x - x_next)
        print(f"Итерация {step:2d}: x = {x_next:.6f}, |x_n - x_n+1| = {diff:.6f}")
        if diff < eps:
            print(f"ИТОГ: корень x = {x_next:.6f}, проверка f(x) = {f(x_next):.6e}")
            break
        x = x_next

# Запуск для всех интервалов уравнения а)
solve_simple_iteration(fa, dfa, -0.95, -0.9, name="Уравнение а), корень 1")
solve_simple_iteration(fa, dfa, 1.4, 2.4, name="Уравнение а), корень 2")

# Запуск для всех интервалов уравнения б)
solve_simple_iteration(fb, dfb, -10.1, -9.8, name="Уравнение б), корень 1")
solve_simple_iteration(fb, dfb, 0.0, 0.5, name="Уравнение б), корень 2")
solve_simple_iteration(fb, dfb, 1.5, 2.0, name="Уравнение б), корень 3")
