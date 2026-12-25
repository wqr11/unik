import math

# Функции, их первые и вторые производные
def fa(x):
    return x * math.log(x + 1, 3) - 2

def dfa(x):
    return math.log(x + 1, 3) + x / ((x + 1) * math.log(3))

def d2fa(x):
    return (x + 2) / (((x + 1) ** 2) * math.log(3))

def fb(x):
    return ((x - 1) ** 2) * math.log10(x + 11) - 1

def dfb(x):
    return 2 * (x - 1) * math.log10(x + 11) + ((x - 1) ** 2) / ((x + 11) * math.log(10))

def d2fb(x):
    ln10 = math.log(10)
    return 2 * math.log10(x + 11) + 4 * (x - 1) / ((x + 11) * ln10) - ((x - 1) ** 2) / (((x + 11) ** 2) * ln10)

# Метод касательных (Ньютона) с выводом шагов
def solve_newton(f, df, d2f, a, b, eps=1e-4, name=""):
    print(f"\n--- Метод касательных (Ньютона): {name} на отрезке [{a}; {b}] ---")
    x = a if f(a) * d2f(a) > 0 else b
    print(f"Выбрано начальное приближение x0 = {x:.6f}")
    step = 0
    while abs(f(x)) >= eps:
        x = x - f(x) / df(x)
        step += 1
        print(f"Итерация {step:2d}: x = {x:.6f}, f(x) = {f(x):.6e}")
    print(f"ИТОГ: корень x = {x:.6f}, проверка f(x) = {f(x):.6e}")

# Запуск для уравнения а)
solve_newton(fa, dfa, d2fa, -0.95, -0.9, name="Уравнение а), корень 1")
solve_newton(fa, dfa, d2fa, 1.4, 2.4, name="Уравнение а), корень 2")

# Запуск для уравнения б)
solve_newton(fb, dfb, d2fb, -10.1, -9.8, name="Уравнение б), корень 1")
solve_newton(fb, dfb, d2fb, 0.0, 0.5, name="Уравнение б), корень 2")
solve_newton(fb, dfb, d2fb, 1.5, 2.0, name="Уравнение б), корень 3")
