// Метод дихотомии (вариант 12)
function y = f(x)
    y = 0.1 * x^3 - 2 * x^2 + 10 * x;
endfunction

a = 2;
b = 4;
eps = 0.01;
delta = 0.002;
iter = 0;
evals = 0;

while (b - a) >= 2 * eps
    x1 = (a + b) / 2 - delta;
    x2 = (a + b) / 2 + delta;
    f1 = f(x1);
    f2 = f(x2);
    evals = evals + 2;
    if f1 < f2 then
        a = x1;
    else
        b = x2;
    end
    iter = iter + 1;
end

x_opt = (a + b) / 2;
f_max = f(x_opt);
mprintf("Метод дихотомии: x_max = %.4f, f(x_max) = %.4f, итераций = %d, вычислений = %d\n", x_opt, f_max, iter, evals);
