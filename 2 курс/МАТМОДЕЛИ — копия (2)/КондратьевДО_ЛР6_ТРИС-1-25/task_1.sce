// Подынтегральная функция для задания 1 (вариант 3)
function y = f1(x)
    y = x ./ (4 + x.^4);
endfunction

// Первообразная для точного значения
function y = F1(x)
    y = 0.25 * atan((x^2) / 2);
endfunction

// Параметры интегрирования
a = 0;
b = 0.9;
h = 0.05;
n = round((b - a) / h);
exact = F1(b) - F1(a);

// Сетка узлов
x = a:h:b;

// Метод левых прямоугольников
I_left = h * sum(f1(x(1:n)));

// Метод правых прямоугольников
I_right = h * sum(f1(x(2:n+1)));

// Метод средних прямоугольников
x_mid = a + ((0:n-1) + 0.5) * h;
I_mid = h * sum(f1(x_mid));

// Метод трапеций (также можно использовать встроенную inttrap(x, f1(x)))
I_trap = h * (0.5 * (f1(a) + f1(b)) + sum(f1(x(2:n))));

// Метод Симпсона
I_simp = (h / 3) * (f1(a) + 4 * sum(f1(x(2:2:n))) + 2 * sum(f1(x(3:2:n-1))) + f1(b));

// Вывод результатов Шага 1
mprintf("--- Задание 1 (Вариант 3, n = %d, h = %.2f) ---\n", n, h);
mprintf("Точное значение:       %.8f\n", exact);
mprintf("Левые прямоугольники:  %.8f | Ошибка: %.2e\n", I_left, abs(exact - I_left));
mprintf("Правые прямоугольники: %.8f | Ошибка: %.2e\n", I_right, abs(exact - I_right));
mprintf("Средние прямоугольники:%.8f | Ошибка: %.2e\n", I_mid, abs(exact - I_mid));
mprintf("Метод трапеций:        %.8f | Ошибка: %.2e\n", I_trap, abs(exact - I_trap));
mprintf("Метод Симпсона:        %.8f | Ошибка: %.2e\n", I_simp, abs(exact - I_simp));

