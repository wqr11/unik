function [init_z, x, opt_z] = solve_transport_scilab(a, b, c)
    // Балансировка открытой модели
    if sum(a) > sum(b) then
        b = [b, sum(a) - sum(b)];
        c = [c, zeros(size(c, 1), 1)];
    elseif sum(a) < sum(b) then
        a = [a, sum(b) - sum(a)];
        c = [c; zeros(1, size(c, 2))];
    end
    
    m = size(c, 1);
    n = size(c, 2);
    x = zeros(m, n);
    basis = zeros(m, n);
    
    // Опорный план методом минимальной стоимости
    rem_a = a;
    rem_b = b;
    act_r = ones(1, m);
    act_c = ones(1, n);
    
    while sum(act_r) > 0 & sum(act_c) > 0
        min_c = %inf;
        bi = 1;
        bj = 1;
        for i = 1:m
            if act_r(i) == 0 then continue; end
            for j = 1:n
                if act_c(j) == 0 then continue; end
                if c(i, j) < min_c then
                    min_c = c(i, j);
                    bi = i;
                    bj = j;
                end
            end
        end
        qty = min(rem_a(bi), rem_b(bj));
        x(bi, bj) = qty;
        basis(bi, bj) = 1;
        rem_a(bi) = rem_a(bi) - qty;
        rem_b(bj) = rem_b(bj) - qty;
        if abs(rem_a(bi)) < 1e-9 & sum(act_r) > 1 then
            act_r(bi) = 0;
        elseif abs(rem_b(bj)) < 1e-9 & sum(act_c) > 1 then
            act_c(bj) = 0;
        else
            if abs(rem_a(bi)) < 1e-9 then act_r(bi) = 0; end
            if abs(rem_b(bj)) < 1e-9 then act_c(bj) = 0; end
        end
    end
    
    // Устранение вырожденности
    while sum(basis) < m + n - 1
        for i = 1:m
            for j = 1:n
                if basis(i, j) == 0 then
                    basis(i, j) = 1;
                    break;
                end
            end
            if sum(basis) == m + n - 1 then break; end
        end
    end
    
    init_z = sum(x .* c);
    
    // Оптимизация методом потенциалов
    while %t
        u = %nan * ones(1, m);
        v = %nan * ones(1, n);
        u(1) = 0;
        while or(isnan(u)) | or(isnan(v))
            for i = 1:m
                for j = 1:n
                    if basis(i, j) == 1 then
                        if ~isnan(u(i)) & isnan(v(j)) then
                            v(j) = c(i, j) - u(i);
                        elseif isnan(u(i)) & ~isnan(v(j)) then
                            u(i) = c(i, j) - v(j);
                        end
                    end
                end
            end
        end
        
        min_s = 0;
        ei = -1;
        ej = -1;
        for i = 1:m
            for j = 1:n
                if basis(i, j) == 0 then
                    s_ij = c(i, j) - (u(i) + v(j));
                    if s_ij < min_s - 1e-9 then
                        min_s = s_ij;
                        ei = i;
                        ej = j;
                    end
                end
            end
        end
        
        if ei == -1 then
            break;
        end
        
        // Поиск замкнутого цикла итеративным отсечением тупиков
        deg_b = basis;
        deg_b(ei, ej) = 1;
        changed = %t;
        while changed
            changed = %f;
            for i = 1:m
                if sum(deg_b(i, :)) == 1 then
                    deg_b(i, :) = 0;
                    changed = %t;
                end
            end
            for j = 1:n
                if sum(deg_b(:, j)) == 1 then
                    deg_b(:, j) = 0;
                    changed = %t;
                end
            end
        end
        
        // Обход вершин цикла
        cycle_r = ei;
        cycle_c = ej;
        move_row = %t;
        while %t
            cr = cycle_r($);
            cc = cycle_c($);
            if move_row then
                for nc = 1:n
                    if nc <> cc & deg_b(cr, nc) == 1 then
                        cycle_r = [cycle_r, cr];
                        cycle_c = [cycle_c, nc];
                        break;
                    end
                end
                move_row = %f;
            else
                for nr = 1:m
                    if nr <> cr & deg_b(nr, cc) == 1 then
                        cycle_r = [cycle_r, nr];
                        cycle_c = [cycle_c, cc];
                        break;
                    end
                end
                move_row = %t;
            end
            if cycle_r($) == ei & cycle_c($) == ej then
                cycle_r = cycle_r(1:$-1);
                cycle_c = cycle_c(1:$-1);
                break;
            end
        end
        
        theta = %inf;
        for k = 2:2:length(cycle_r)
            if x(cycle_r(k), cycle_c(k)) < theta then
                theta = x(cycle_r(k), cycle_c(k));
            end
        end
        
        for k = 1:length(cycle_r)
            if modulo(k, 2) == 1 then
                x(cycle_r(k), cycle_c(k)) = x(cycle_r(k), cycle_c(k)) + theta;
            else
                x(cycle_r(k), cycle_c(k)) = x(cycle_r(k), cycle_c(k)) - theta;
            end
        end
        
        basis(ei, ej) = 1;
        for k = 2:2:length(cycle_r)
            if abs(x(cycle_r(k), cycle_c(k))) < 1e-9 then
                x(cycle_r(k), cycle_c(k)) = 0;
                basis(cycle_r(k), cycle_c(k)) = 0;
                break;
            end
        end
    end
    
    opt_z = sum(x .* c);
endfunction

// Данные Задачи 2 (для Варианта 13: a=16, b=18, c=16, d=14, e=12, f=15)
a2 = [30 50 45];
b2 = [40 25 35 40];
c2 = [12 16 14 16; 18 20 18 17; 19 14 16 12];

[init_z2, opt_x2, opt_z2] = solve_transport_scilab(a2, b2, c2);
disp("=== ЗАДАЧА 2 ===");
disp("Стоимость опорного плана:", init_z2);
disp("Оптимальный план X*:");
disp(opt_x2);
disp("Минимальные затраты Z_min:", opt_z2);
