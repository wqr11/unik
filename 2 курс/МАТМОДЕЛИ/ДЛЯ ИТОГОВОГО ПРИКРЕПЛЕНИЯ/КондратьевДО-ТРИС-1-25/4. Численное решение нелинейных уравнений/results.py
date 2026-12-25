import math

# Определение функций и производных для сводной проверки
def fa(x): return x * math.log(x + 1, 3) - 2
def dfa(x): return math.log(x + 1, 3) + x / ((x + 1) * math.log(3))
def d2fa(x): return (x + 2) / (((x + 1) ** 2) * math.log(3))

def fb(x): return ((x - 1) ** 2) * math.log10(x + 11) - 1
def dfb(x): return 2 * (x - 1) * math.log10(x + 11) + ((x - 1) ** 2) / ((x + 11) * math.log(10))
def d2fb(x):
    ln10 = math.log(10)
    return 2 * math.log10(x + 11) + 4 * (x - 1) / ((x + 11) * ln10) - ((x - 1) ** 2) / (((x + 11) ** 2) * ln10)

def run_summary(f, df, d2f, a, b, label, eps=1e-4):
    # Простая итерация
    xs = [a + i * (b - a) / 100.0 for i in range(101)]
    k = (1.0 if df((a + b) / 2.0) > 0 else -1.0) * (max(abs(df(v)) for v in xs) / 2.0 + 0.1)
    x_si = a + 0.3 * (b - a)
    it_si = 0
    while True:
        xn = x_si - f(x_si) / k
        it_si += 1
        if abs(x_si - xn) < eps:
            x_si = xn
            break
        x_si = xn
    # Бисекция
    la, lb = a, b
    it_b = 0
    while True:
        x_b = (la + lb) / 2.0
        it_b += 1
        if abs(f(x_b)) < eps or abs(lb - la) < eps:
            break
        if f(la) * f(x_b) < 0:
            lb = x_b
        else:
            la = x_b
    # Ньютон
    x_n = a if f(a) * d2f(a) > 0 else b
    it_n = 0
    while abs(f(x_n)) >= eps:
        x_n = x_n - f(x_n) / df(x_n)
        it_n += 1
    print(f"{label:<16} | Прост.ит: {x_si:9.5f} ({it_si:2d} ит.) | Бисекция: {x_b:9.5f} ({it_b:2d} ит.) | Ньютон: {x_n:9.5f} ({it_n:2d} ит.) | |f(x_n)|={abs(f(x_n)):.1e}")

print("СВОДНАЯ ТАБЛИЦА РЕЗУЛЬТАТОВ И ПРОВЕРКИ:")
run_summary(fa, dfa, d2fa, -0.95, -0.9, "Ур. а), x1")
run_summary(fa, dfa, d2fa, 1.4, 2.4, "Ур. а), x2")
run_summary(fb, dfb, d2fb, -10.1, -9.8, "Ур. б), x1")
run_summary(fb, dfb, d2fb, 0.0, 0.5, "Ур. б), x2")
run_summary(fb, dfb, d2fb, 1.5, 2.0, "Ур. б), x3")
