// Функции и первые производные
function y = fa(x)
    y = x * log(x + 1) / log(3) - 2;
endfunction

function y = dfa(x)
    y = log(x + 1) / log(3) + x / ((x + 1) * log(3));
endfunction

function y = fb(x)
    y = ((x - 1) ^ 2) * log10(x + 11) - 1;
endfunction

function y = dfb(x)
    y = 2 * (x - 1) * log10(x + 11) + ((x - 1) ^ 2) / ((x + 11) * log(10));
endfunction

// Функция метода простой итерации
function solve_simple_iter(f, df, a, b, eps, label)
    mprintf("\n--- Метод простой итерации: %s на отрезке [%.2f; %.2f] ---\n", label, a, b);
    xs = linspace(a, b, 101);
    q_max = max(abs(feval(xs, df)));
    if df((a + b) / 2) > 0 then
        sgn = 1;
    else
        sgn = -1;
    end
    k = sgn * (q_max / 2 + 0.1);
    x = a + 0.3 * (b - a);
    mprintf("Коэффициент k = %.4f, x0 = %.6f\n", k, x);
    step = 0;
    while %t
        x_next = x - f(x) / k;
        step = step + 1;
        diff = abs(x - x_next);
        mprintf("Итерация %2d: x = %.6f, |x_n - x_n+1| = %.6f\n", step, x_next, diff);
        if diff < eps then
            mprintf("ИТОГ: x = %.6f, проверка f(x) = %.6e\n", x_next, f(x_next));
            break;
        end
        x = x_next;
    end
endfunction

// Вызов для уравнения а) и б)
solve_simple_iter(fa, dfa, -0.95, -0.9, 1e-4, "Уравнение а), корень 1");
solve_simple_iter(fa, dfa, 1.4, 2.4, 1e-4, "Уравнение а), корень 2");
solve_simple_iter(fb, dfb, -10.1, -9.8, 1e-4, "Уравнение б), корень 1");
solve_simple_iter(fb, dfb, 0.0, 0.5, 1e-4, "Уравнение б), корень 2");
solve_simple_iter(fb, dfb, 1.5, 2.0, 1e-4, "Уравнение б), корень 3");
