// Целевая функция и градиент
function y = f_obj(x)
    y = x(1)^2 + 16 * x(2)^2;
endfunction

function g = grad_f(x)
    g = [2 * x(1); 32 * x(2)];
endfunction

// Одномерный поиск оптимального шага h методом золотого сечения на [a, b]
function h_opt = find_step(xk, g)
    a = 0;
    b = 1;
    // Расширяем правую границу, если функция всё ещё убывает
    while f_obj(xk - b * g) < f_obj(xk - (b/2) * g)
        b = b * 2;
    end
    
    phi_g = (sqrt(5) - 1) / 2;
    tol = 1e-7;
    c = b - phi_g * (b - a);
    d = a + phi_g * (b - a);
    
    while abs(b - a) > tol
        if f_obj(xk - c * g) < f_obj(xk - d * g) then
            b = d;
        else
            a = c;
        end
        c = b - phi_g * (b - a);
        d = a + phi_g * (b - a);
    end
    h_opt = (a + b) / 2;
endfunction

// Реализация метода наискорейшего спуска
xk = [2; 2];
eps = 0.001;
max_iter = 1000;

for k = 1:max_iter
    g = grad_f(xk);
    if norm(g) < eps then
        break;
    end
    
    // Одномерный поиск оптимального шага вдоль антиградиента
    hk = find_step(xk, g);
    
    x_next = xk - hk * g;
    if (abs(f_obj(x_next) - f_obj(xk)) < eps) & (norm(x_next - xk) < eps) then
        xk = x_next;
        break;
    end
    xk = x_next;
end

mprintf("=== Метод наискорейшего спуска ===\n");
mprintf("Количество итераций: %d\n", k);
mprintf("Точка минимума: x1 = %.6f, x2 = %.6f\n", xk(1), xk(2));
mprintf("Значение функции: f(x) = %.8f\n", f_obj(xk));
