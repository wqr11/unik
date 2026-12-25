// Правая часть уравнения а) варианта 13 (строка 13, 18)
function yd = f_a(x, y)
    yd = x + sin(y / 7);
endfunction

// Метод Эйлера
function [x, y] = euler_method(f, x0, y0, h, n)
    x = zeros(1, n + 1);
    y = zeros(1, n + 1);
    x(1) = x0;
    y(1) = y0;
    for i = 1:n
        x(i + 1) = x(i) + h;
        y(i + 1) = y(i) + h * f(x(i), y(i));
    end
endfunction

// Метод Рунге-Кутта 4-го порядка
function [x, y] = rk4_method(f, x0, y0, h, n)
    x = zeros(1, n + 1);
    y = zeros(1, n + 1);
    x(1) = x0;
    y(1) = y0;
    for i = 1:n
        k0 = h * f(x(i), y(i));
        k1 = h * f(x(i) + h / 2, y(i) + k0 / 2);
        k2 = h * f(x(i) + h / 2, y(i) + k1 / 2);
        k3 = h * f(x(i) + h, y(i) + k2);
        x(i + 1) = x(i) + h;
        y(i + 1) = y(i) + (k0 + 2 * k1 + 2 * k2 + k3) / 6;
    end
endfunction

// Исходные данные для уравнения а)
x0_a = 0.6;
y0_a = 0.5;
h = 0.1;
n = 15;

// Вычисление решений
[xa_e, ya_e] = euler_method(f_a, x0_a, y0_a, h, n);
[xa_r, ya_r] = rk4_method(f_a, x0_a, y0_a, h, n);

// Вывод таблицы результатов в консоль
mprintf("Уравнение а): Вариант 13 (13, 18)\n");
mprintf("  i |     x |    y_Euler |      y_RK4 |     |diff|\n");
mprintf("------------------------------------------------\n");
for i = 1:(n + 1)
    diff_val = abs(ya_e(i) - ya_r(i));
    mprintf("%3d | %5.1f | %10.6f | %10.6f | %10.6f\n", i - 1, xa_e(i), ya_e(i), ya_r(i), diff_val);
end
