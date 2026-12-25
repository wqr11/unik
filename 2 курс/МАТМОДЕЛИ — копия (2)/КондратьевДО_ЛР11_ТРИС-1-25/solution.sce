clc;
// Вывод симплекс-таблицы 
function print_tab(T, r_names, c_names, title_str)
    mprintf("\n%s\n", title_str);
    mprintf("Базис   | %8s %8s %8s\n", c_names(1), c_names(2), c_names(3));
    for i = 1:size(T, 1)
        mprintf("%s      | %8.3f %8.3f %8.3f\n", r_names(i), T(i,1), T(i,2), T(i,3));
    end
endfunction

function [T_new, r_new, c_new] = pivot_step(T, r_names, c_names, p_row, p_col)
    [rows, cols] = size(T);
    T_new = zeros(rows, cols);
    piv = T(p_row, p_col);
    T_new(p_row, p_col) = 1 / piv;
    for j = 1:cols
        if j <> p_col then
            T_new(p_row, j) = T(p_row, j) / piv;
        end
    end
    for i = 1:rows
        if i <> p_row then
            T_new(i, p_col) = -T(i, p_col) / piv;
        end
    end
    for i = 1:rows
        for j = 1:cols
            if i <> p_row & j <> p_col then
                T_new(i, j) = T(i, j) - (T(i, p_col) * T(p_row, j)) / piv;
            end
        end
    end
    r_new = r_names;
    c_new = c_names;
    r_new(p_row) = c_names(p_col);
    c_new(p_col) = r_names(p_row);
endfunction

function run_simplex(mode_str)
    T = [
        18,  6,  4;
        -1,  0, -2;
        -5, -2, -1;
         0, -3, -2
    ];
    r_names = ["x3"; "x4"; "x5"; "Z "];
    c_names = ["Св.член"; "x1"; "x2"];
    step_num = 0;
    mprintf("\n================ ПОИСК %s ================\n", convstr(mode_str, "u"));
    print_tab(T, r_names, c_names, "Итерация 0 (начальная)");

    while %t
        b = T(1:3, 1);
        if min(b) < -1e-9 then
            best_val = 0;
            p_col = -1;
            for r = 1:3
                if b(r) < -1e-9 then
                    for c = 2:3
                        if T(r, c) < best_val then
                            best_val = T(r, c);
                            p_col = c;
                        end
                    end
                end
            end
            min_rat = %inf;
            p_row = -1;
            for r = 1:3
                if T(r, p_col) <> 0 then
                    rat = b(r) / T(r, p_col);
                    if rat >= 0 & rat < min_rat then
                        min_rat = rat;
                        p_row = r;
                    end
                end
            end
        else
            z_row = T(4, 2:3);
            if mode_str == "max" then
                if min(z_row) >= -1e-9 then
                    mprintf("\nОптимальное решение (max) найдено!\n");
                    break;
                end
                [val, idx] = min(z_row);
            else
                if max(z_row) <= 1e-9 then
                    mprintf("\nОптимальное решение (min) найдено!\n");
                    break;
                end
                [val, idx] = max(z_row);
            end
            p_col = idx + 1;
            min_rat = %inf;
            p_row = -1;
            for r = 1:3
                if T(r, p_col) > 1e-9 then
                    rat = b(r) / T(r, p_col);
                    if rat < min_rat then
                        min_rat = rat;
                        p_row = r;
                    end
                end
            end
        end
        step_num = step_num + 1;
        [T, r_names, c_names] = pivot_step(T, r_names, c_names, p_row, p_col);
        print_tab(T, r_names, c_names, "Итерация " + string(step_num));
    end

    mprintf("\nРезультат (%s): Z_%s = %.4f\n", mode_str, mode_str, T(4, 1));
    for i = 1:3
        mprintf("Базисная переменная %s = %.4f\n", r_names(i), T(i, 1));
    end
endfunction

// Запуск симплекс-метода для максимума и минимума
run_simplex("max");
run_simplex("min");

// Проверка встроенной функцией karmarkar
Aeq = [
    6, 4,  1,  0,  0;
    0, 2,  0, -1,  0;
    2, 1,  0,  0, -1
];
beq = [18; 1; 5];
x0 = [2.5; 0.75; 0; 0.5; 0.75];

[x_min, f_min] = karmarkar(Aeq, beq, [3; 2; 0; 0; 0], x0);
[x_max, f_max] = karmarkar(Aeq, beq, [-3; -2; 0; 0; 0], x0);

mprintf("\n================ ПРОВЕРКА (SCILAB KARMARKAR) ================\n");
mprintf("Максимум: Z_max = %.4f, x1 = %.4f, x2 = %.4f\n", -f_max, x_max(1), x_max(2));
mprintf("Минимум:  Z_min = %.4f, x1 = %.4f, x2 = %.4f\n", f_min, x_min(1), x_min(2));

