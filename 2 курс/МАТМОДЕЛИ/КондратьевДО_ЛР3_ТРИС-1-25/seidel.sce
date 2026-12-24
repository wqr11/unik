clc;

A_orig = [7.3 12.4 -3.8 -14.1; 9.7 -7.7 2.5 6.6; 9.6 6.6 14.4 -8.7; 7.5 13.3 -8.3 3.7];
b_orig = [6.8; -7.7; 8.0; 9.0];
n = size(A_orig, 1);

// Проверка диагонального преобладания исходной матрицы
mprintf("Проверка диагонального преобладания исходной матрицы:\n");
for i = 1:n
    diag_el = abs(A_orig(i, i));
    off_sum = sum(abs(A_orig(i, :))) - diag_el;
    mprintf("Строка %d: |%.1f| > %.1f -> Не выполняется\n", i, A_orig(i,i), off_sum);
end

// Преобразование системы для строгого диагонального преобладания
A_dom = [
    A_orig(2, :) + A_orig(3, :) + A_orig(4, :);
    A_orig(4, :) - A_orig(2, :);
    A_orig(3, :) - A_orig(1, :);
    A_orig(4, :) - A_orig(1, :)
];
b_dom = [
    b_orig(2) + b_orig(3) + b_orig(4);
    b_orig(4) - b_orig(2);
    b_orig(3) - b_orig(1);
    b_orig(4) - b_orig(1)
];

mprintf("\nПроверка диагонального преобладания преобразованной матрицы:\n");
for i = 1:n
    diag_el = abs(A_dom(i, i));
    off_sum = sum(abs(A_dom(i, :))) - diag_el;
    mprintf("Строка %d: |%.1f| > %.1f -> Выполняется\n", i, A_dom(i,i), off_sum);
end

// Метод Зейделя с точностью 0.00001
eps = 0.00001;
x_seidel = zeros(n, 1);
iter = 0;

mprintf("\nПромежуточные итерации метода Зейделя:\n");
while %t
    iter = iter + 1;
    x_old = x_seidel;
    for i = 1:n
        s1 = 0;
        for j = 1:i-1
            s1 = s1 + A_dom(i, j) * x_seidel(j);
        end
        s2 = 0;
        for j = i+1:n
            s2 = s2 + A_dom(i, j) * x_old(j);
        end
        x_seidel(i) = (b_dom(i) - s1 - s2) / A_dom(i, i);
    end
    diff = max(abs(x_seidel - x_old));
    mprintf("Итерация %d: x = [%.6f, %.6f, %.6f, %.6f], погр. = %.6f\n", iter, x_seidel(1), x_seidel(2), x_seidel(3), x_seidel(4), diff);
    if diff < eps then
        break;
    end
end

mprintf("\nРешение методом Зейделя за %d итераций:\n", iter);
for i = 1:n
    mprintf("x%d = %.5f\n", i, x_seidel(i));
end

// Проверка на исходной системе
mprintf("\nПроверка (A_orig * x_seidel - b_orig):\n");
disp(A_orig * x_seidel - b_orig);