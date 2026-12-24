// Функции, первые и вторые производные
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

// Функция метода касательных (Ньютона)
function solve_newton(f, df, d2f, a, b, eps, label)
    mprintf("\n--- Метод касательных: %s на отрезке [%.2f; %.2f] ---\n", label, a, b);
    if f(a) * d2f(a) > 0 then
        x = a;
    else
        x = b;
    end
    mprintf("Начальное приближение x0 = %.6f\n", x);
    step = 0;
    while abs(f(x)) >= eps
        x = x - f(x) / df(x);
        step = step + 1;
        mprintf("Итерация %2d: x = %.6f, f(x) = %.6e\n", step, x, f(x));
    end
    mprintf("ИТОГ: x = %.6f, проверка f(x) = %.6e\n", x, f(x));
endfunction

// Вызов для уравнения а) и б)
solve_newton(fa, dfa, d2fa, -0.95, -0.9, 1e-4, "Уравнение а), корень 1");
solve_newton(fa, dfa, d2fa, 1.4, 2.4, 1e-4, "Уравнение а), корень 2");
solve_newton(fb, dfb, d2fb, -10.1, -9.8, 1e-4, "Уравнение б), корень 1");
solve_newton(fb, dfb, d2fb, 0.0, 0.5, 1e-4, "Уравнение б), корень 2");
solve_newton(fb, dfb, d2fb, 1.5, 2.0, 1e-4, "Уравнение б), корень 3");
