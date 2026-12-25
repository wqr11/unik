// Функции и производные для сводной проверки
function y = fa(x)
    y = x * log(x + 1) / log(3) - 2;
endfunction

function y = dfa(x)
    y = log(x + 1) / log(3) + x / ((x + 1) * log(3));
endfunction

function y = d2fa(x)
    y = (x + 2) / (((x + 1) ^ 2) * log(3));
endfunction

function y = fb(x)
    y = ((x - 1) ^ 2) * log10(x + 11) - 1;
endfunction

function y = dfb(x)
    y = 2 * (x - 1) * log10(x + 11) + ((x - 1) ^ 2) / ((x + 11) * log(10));
endfunction

function y = d2fb(x)
    ln10 = log(10);
    y = 2 * log10(x + 11) + 4 * (x - 1) / ((x + 11) * ln10) - ((x - 1) ^ 2) / (((x + 11) ^ 2) * ln10);
endfunction

// Функция сводной проверки
function run_summary(f, df, d2f, a, b, label)
    eps = 1e-4;
    xs = linspace(a, b, 101);
    if df((a + b) / 2) > 0 then sgn = 1; else sgn = -1; end
    k = sgn * (max(abs(feval(xs, df))) / 2 + 0.1);
    x_si = a + 0.3 * (b - a);
    it_si = 0;
    while %t
        xn = x_si - f(x_si) / k;
        it_si = it_si + 1;
        if abs(x_si - xn) < eps then x_si = xn; break; end
        x_si = xn;
    end
    la = a; lb = b; it_b = 0;
    while %t
        x_b = (la + lb) / 2;
        it_b = it_b + 1;
        if abs(f(x_b)) < eps | abs(lb - la) < eps then break; end
        if f(la) * f(x_b) < 0 then lb = x_b; else la = x_b; end
    end
    if f(a) * d2f(a) > 0 then x_n = a; else x_n = b; end
    it_n = 0;
    while abs(f(x_n)) >= eps
        x_n = x_n - f(x_n) / df(x_n);
        it_n = it_n + 1;
    end
    mprintf("%-12s | Прост.ит: %9.5f (%2d) | Бисекция: %9.5f (%2d) | Ньютон: %9.5f (%2d) | |f(x)|=%.1e\n", label, x_si, it_si, x_b, it_b, x_n, it_n, abs(f(x_n)));
endfunction

mprintf("СВОДНАЯ ТАБЛИЦА РЕЗУЛЬТАТОВ И ПРОВЕРКИ:\n");
run_summary(fa, dfa, d2fa, -0.95, -0.9, "Ур. а), x1");
run_summary(fa, dfa, d2fa, 1.4, 2.4, "Ур. а), x2");
run_summary(fb, dfb, d2fb, -10.1, -9.8, "Ур. б), x1");
run_summary(fb, dfb, d2fb, 0.0, 0.5, "Ур. б), x2");
run_summary(fb, dfb, d2fb, 1.5, 2.0, "Ур. б), x3");
