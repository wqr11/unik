// Метод золотого сечения (вариант 12)
function y = f(x)
    y = 0.1 * x^3 - 2 * x^2 + 10 * x;
endfunction

a = 2;
b = 4;
eps = 0.01;
r1 = (3 - sqrt(5)) / 2;
r2 = (sqrt(5) - 1) / 2;

x1 = a + r1 * (b - a);
x2 = a + r2 * (b - a);
f1 = f(x1);
f2 = f(x2);
evals = 2;
iter = 1;

while (b - a) >= eps
    if f1 < f2 then
        a = x1;
        x1 = x2;
        f1 = f2;
        x2 = a + r2 * (b - a);
        f2 = f(x2);
    else
        b = x2;
        x2 = x1;
        f2 = f1;
        x1 = a + r1 * (b - a);
        f1 = f(x1);
    end
    evals = evals + 1;
    iter = iter + 1;
end

x_opt = (a + b) / 2;
f_max = f(x_opt);
mprintf("Метод золотого сечения: x_max = %.4f, f(x_max) = %.4f, итераций = %d, вычислений = %d\n", x_opt, f_max, iter, evals);
