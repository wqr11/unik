// Целевая функция варианта 13
function y = f_obj(v)
    y = v(1)^2 + 16 * v(2)^2;
endfunction

// Реализация метода Гаусса-Зейделя
x_vec = [2; 2];
eps = 0.001;
max_iter = 100;
f_prev = f_obj(x_vec);

for k = 1:max_iter
    // Одномерный поиск по первой координате при фиксированной второй
    deff('y = f1(t)', 'y = f_obj([t; x_vec(2)])');
    [f_val, x_vec(1)] = optim(list(NDcost, f1), x_vec(1));
    
    // Одномерный поиск по второй координате при фиксированной первой
    deff('y = f2(t)', 'y = f_obj([x_vec(1); t])');
    [f_curr, x_vec(2)] = optim(list(NDcost, f2), x_vec(2));
    
    if abs(f_curr - f_prev) < eps then
        break;
    end
    f_prev = f_curr;
end

mprintf("=== Метод Гаусса-Зейделя ===\n");
mprintf("Количество циклов: %d\n", k);
mprintf("Точка минимума: x1 = %.6f, x2 = %.6f\n", x_vec(1), x_vec(2));
mprintf("Значение функции: f(x) = %.6f\n", f_curr);