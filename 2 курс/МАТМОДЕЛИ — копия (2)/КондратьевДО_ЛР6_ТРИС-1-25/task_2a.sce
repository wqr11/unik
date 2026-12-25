// Подынтегральная функция для задания 2а (вариант 13)
function y = f2a(x)
    y = sin(0.2 * x - 3) ./ (x.^2 + 1);
endfunction

// Параметры интегрирования [3; 4], n = 20
a = 3;
b = 4;
n = 20;
h = (b - a) / n;

// Эталонное значение через встроенную функцию intg
exact = intg(a, b, f2a);

// Сетка узлов и расчет пятью методами
x = a:h:b;
I_left = h * sum(f2a(x(1:n)));
I_right = h * sum(f2a(x(2:n+1)));
x_mid = a + ((0:n-1) + 0.5) * h;
I_mid = h * sum(f2a(x_mid));
I_trap = h * (0.5 * (f2a(a) + f2a(b)) + sum(f2a(x(2:n))));
I_simp = (h / 3) * (f2a(a) + 4 * sum(f2a(x(2:2:n))) + 2 * sum(f2a(x(3:2:n-1))) + f2a(b));

// Вывод результатов Шага 2
mprintf("--- Задание 2а (Вариант 13, n = %d) ---\n", n);
mprintf("Эталонное (intg):      %.8f\n", exact);
mprintf("Левые прямоугольники:  %.8f | Ошибка: %.2e\n", I_left, abs(exact - I_left));
mprintf("Правые прямоугольники: %.8f | Ошибка: %.2e\n", I_right, abs(exact - I_right));
mprintf("Средние прямоугольники:%.8f | Ошибка: %.2e\n", I_mid, abs(exact - I_mid));
mprintf("Метод трапеций:        %.8f | Ошибка: %.2e\n", I_trap, abs(exact - I_trap));
mprintf("Метод Симпсона:        %.8f | Ошибка: %.2e\n", I_simp, abs(exact - I_simp));
