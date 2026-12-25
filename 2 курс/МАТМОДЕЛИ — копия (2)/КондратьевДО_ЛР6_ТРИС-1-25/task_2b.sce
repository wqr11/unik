// Подынтегральная функция для задания 2б (вариант 13)
function y = f2b(x)
    y = sqrt(1 - 0.1 * (sin(x).^2));
endfunction

// Параметры интегрирования [0; %pi/2], n = 20
a = 0;
b = %pi / 2;
n = 20;
h = (b - a) / n;

// Эталонное значение через встроенную функцию intg
exact = intg(a, b, f2b);

// Сетка узлов и расчет пятью методами
x = a:h:b;
I_left = h * sum(f2b(x(1:n)));
I_right = h * sum(f2b(x(2:n+1)));
x_mid = a + ((0:n-1) + 0.5) * h;
I_mid = h * sum(f2b(x_mid));
I_trap = h * (0.5 * (f2b(a) + f2b(b)) + sum(f2b(x(2:n))));
I_simp = (h / 3) * (f2b(a) + 4 * sum(f2b(x(2:2:n))) + 2 * sum(f2b(x(3:2:n-1))) + f2b(b));

// Вывод результатов Шага 3
mprintf("--- Задание 2б (Вариант 13, n = %d) ---\n", n);
mprintf("Эталонное (intg):      %.8f\n", exact);
mprintf("Левые прямоугольники:  %.8f | Ошибка: %.2e\n", I_left, abs(exact - I_left));
mprintf("Правые прямоугольники: %.8f | Ошибка: %.2e\n", I_right, abs(exact - I_right));
mprintf("Средние прямоугольники:%.8f | Ошибка: %.2e\n", I_mid, abs(exact - I_mid));
mprintf("Метод трапеций:        %.8f | Ошибка: %.2e\n", I_trap, abs(exact - I_trap));
mprintf("Метод Симпсона:        %.8f | Ошибка: %.2e\n", I_simp, abs(exact - I_simp));
