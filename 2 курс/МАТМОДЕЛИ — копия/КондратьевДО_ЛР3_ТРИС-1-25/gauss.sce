A_init = [7.3, 12.4, -3.8, -14.1; 9.7, -7.7, 2.5, 6.6; 9.6,  6.6, 14.4, -8.7; 7.5, 13.3, -8.3, 3.7];
b_init = [6.8; -7.7; 8.0; 9.0];

// === ЗАДАНИЕ 1: МЕТОД ГАУССА ===
mprintf("=== МЕТОД ГАУССА ===\n");
A = A_init;
b = b_init;
n = length(b);

// Прямой ход метода Гаусса
for k = 1:(n - 1)
    // Выбор главного элемента в столбце k
    [max_val, idx] = max(abs(A(k:n, k)));
    max_row = k + idx - 1;
    if max_row <> k then
        temp_A = A(k, :);
        A(k, :) = A(max_row, :);
        A(max_row, :) = temp_A;
        
        temp_b = b(k);
        b(k) = b(max_row);
        b(max_row) = temp_b;
    end
    
    // Исключение неизвестной
    for i = (k + 1):n
        c = A(i, k) / A(k, k);
        A(i, k:n) = A(i, k:n) - c * A(k, k:n);
        b(i) = b(i) - c * b(k);
    end
    
    // Вывод промежуточной матрицы с 4 знаками после запятой
    mprintf("Этап k = %d:\n", k);
    for r = 1:n
        mprintf("%9.4f %9.4f %9.4f %9.4f | %9.4f\n", A(r,1), A(r,2), A(r,3), A(r,4), b(r));
    end
end

// Обратный ход метода Гаусса
x_gauss = zeros(n, 1);
for i = n:-1:1
    s = 0;
    if i < n then
        s = A(i, (i + 1):n) * x_gauss((i + 1):n);
    end
    x_gauss(i) = (b(i) - s) / A(i, i);
end

mprintf("\nОтвет (метод Гаусса):\n");
for i = 1:n
    mprintf("x%d = %.5f\n", i, x_gauss(i));
end
res_gauss = A_init * x_gauss - b_init;
disp("Проверка метода Гаусса (A*x - b):", res_gauss');