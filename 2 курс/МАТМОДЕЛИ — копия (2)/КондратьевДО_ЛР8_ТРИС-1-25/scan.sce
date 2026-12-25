// Метод сканирования с переменным шагом (вариант 12)
function y = f(x)
    y = 0.1 * x^3 - 2 * x^2 + 10 * x;
endfunction

a = 2;
b = 4;
eps = 0.01;
n = 10;
evals = 0;

while %t
    h = (b - a) / n;
    x_opt = a;
    f_max = f(a);
    evals = evals + 1;
    for i = 1:n
        x_curr = a + i * h;
        y_curr = f(x_curr);
        evals = evals + 1;
        if y_curr > f_max then
            f_max = y_curr;
            x_opt = x_curr;
        end
    end
    if h <= eps then
        break;
    end
    a = max(2, x_opt - h);
    b = min(4, x_opt + h);
end

mprintf("Метод сканирования: x_max = %.4f, f(x_max) = %.4f, вычислений = %d\n", x_opt, f_max, evals);
