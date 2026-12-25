// Целевая функция и градиент
function y = f_obj(x)
    y = x(1)^2 + 16 * x(2)^2;
endfunction

function g = grad_f(x)
    g = [2 * x(1); 32 * x(2)];
endfunction

// Реализация метода градиента с дроблением шага
xk = [2; 2];
h = 0.05;
t = 2;
eps = 0.001;
max_iter = 1000;
G = f_obj(xk);

for k = 1:max_iter
    g = grad_f(xk);
    if norm(g) < eps then
        break;
    end
    while %t
        x_next = xk - h * g;
        Y = f_obj(x_next);
        if Y <= G then
            break;
        end
        h = h / t;
    end
    if (abs(Y - G) < eps) & (norm(x_next - xk) < eps) then
        xk = x_next;
        G = Y;
        break;
    end
    xk = x_next;
    G = Y;
end

mprintf("=== Метод градиента ===\n");
mprintf("Количество итераций: %d\n", k);
mprintf("Точка минимума: x1 = %.6f, x2 = %.6f\n", xk(1), xk(2));
mprintf("Значение функции: f(x) = %.6f\n", G);