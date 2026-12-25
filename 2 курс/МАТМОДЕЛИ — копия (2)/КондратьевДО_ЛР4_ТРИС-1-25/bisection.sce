// Исходные функции
function y = fa(x)
    y = x * log(x + 1) / log(3) - 2;
endfunction

function y = fb(x)
    y = ((x - 1) ^ 2) * log10(x + 11) - 1;
endfunction

// Функция метода бисекции
function solve_bisection(f, a, b, eps, label)
    mprintf("\n--- Метод бисекции: %s на отрезке [%.2f; %.2f] ---\n", label, a, b);
    step = 0;
    while %t
        x = (a + b) / 2;
        step = step + 1;
        fx = f(x);
        mprintf("Итерация %2d: x = %.6f, f(x) = %.6f\n", step, x, fx);
        if abs(fx) < eps | abs(b - a) < eps then
            mprintf("ИТОГ: x = %.6f, проверка f(x) = %.6e\n", x, fx);
            break;
        end
        if f(a) * fx < 0 then
            b = x;
        else
            a = x;
        end
    end
endfunction

// Вызов для уравнения а) и б)
solve_bisection(fa, -0.95, -0.9, 1e-4, "Уравнение а), корень 1");
solve_bisection(fa, 1.4, 2.4, 1e-4, "Уравнение а), корень 2");
solve_bisection(fb, -10.1, -9.8, 1e-4, "Уравнение б), корень 1");
solve_bisection(fb, 0.0, 0.5, 1e-4, "Уравнение б), корень 2");
solve_bisection(fb, 1.5, 2.0, 1e-4, "Уравнение б), корень 3");
