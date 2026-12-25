// Табличные данные для интерполяции (Вариант 13)
T = [100.0, 120.0, 140.0, 160.0, 180.0];
P = [101.33, 198.54, 361.36, 618.04, 1002.7];
T_target = 164.0;
n_pts = length(P);
h = T(2) - T(1);

// Построение таблицы конечных разностей
diff = zeros(n_pts, n_pts);
diff(:, 1) = P';
for j = 2:n_pts
    for i = 1:(n_pts - j + 1)
        diff(i, j) = diff(i + 1, j - 1) - diff(i, j - 1);
    end
end

// Первая формула Ньютона (вперед)
q1 = (T_target - T(1)) / h;
p_newt1 = diff(1, 1);
term1 = 1.0;
fact = 1.0;
for j = 2:n_pts
    term1 = term1 * (q1 - j + 2);
    fact = fact * (j - 1);
    p_newt1 = p_newt1 + (term1 / fact) * diff(1, j);
end

// Вторая формула Ньютона (назад)
q2 = (T_target - T(n_pts)) / h;
p_newt2 = diff(n_pts, 1);
term2 = 1.0;
fact = 1.0;
for j = 2:n_pts
    term2 = term2 * (q2 + j - 2);
    fact = fact * (j - 1);
    p_newt2 = p_newt2 + (term2 / fact) * diff(n_pts - j + 1, j);
end

// Функция интерполяции многочленом Лагранжа
function res = lagrange_interp(x_nodes, y_nodes, x_val)
    m = length(x_nodes);
    res = 0.0;
    for i = 1:m
        basis = 1.0;
        for j = 1:m
            if i <> j then
              basis = basis * (x_val - x_nodes(j)) / (x_nodes(i) - x_nodes(j));
            end
        end
        res = res + y_nodes(i) * basis;
    end
endfunction

p_lagr = lagrange_interp(T, P, T_target);

disp("=== Таблица конечных разностей ===");
disp(diff);
mprintf("\n=== Результаты интерполяции для T = 164 C (Вариант 13) ===\n");
mprintf("1-я формула Ньютона: P(164) = %.3f кПа\n", p_newt1);
mprintf("2-я формула Ньютона: P(164) = %.3f кПа\n", p_newt2);
mprintf("Полином Лагранжа (n=4): P(164) = %.3f кПа\n", p_lagr);

// Построение графика интерполяционной кривой
T_dense = linspace(100, 180, 200);
P_dense = zeros(1, 200);
for k = 1:200
    P_dense(k) = lagrange_interp(T, P, T_dense(k));
end

clf();
plot(T_dense, P_dense, 'b-', 'LineWidth', 2);
plot(T, P, 'ko');
plot(T_target, p_lagr, 'r*', 'MarkerSize', 10);
xtitle('Шаг 4. Интерполяция зависимости P(T)', 'Температура T, C', 'Давление P, кПа');
legend(['Полином Лагранжа (n=4)'; 'Узловые точки'; 'Точка T=164 C']);
xgrid();
