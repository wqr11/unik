// Метод Фибоначчи (вариант 12)
function y = f(x)
    y = 0.1 * x^3 - 2 * x^2 + 10 * x;
endfunction

a = 2;
b = 4;
eps = 0.01;

F = [1,1];
while F($) < (b - a) / eps
    F($ + 1) = F($) + F($ - 1);
end
N = length(F) - 1;

x1 = a + (F(N - 1) / F(N + 1)) * (b - a);
x2 = a + (F(N) / F(N + 1)) * (b - a);
f1 = f(x1);
f2 = f(x2);
evals = 2;

for k = 1:(N - 3)
    if f1 < f2 then
        a = x1;
        x1 = x2;
        f1 = f2;
        x2 = a + (F(N - k) / F(N - k + 1)) * (b - a);
        f2 = f(x2);
    else
        b = x2;
        x2 = x1;
        f2 = f1;
        x1 = a + (F(N - k - 1) / F(N - k + 1)) * (b - a);
        f1 = f(x1);
    end
    evals = evals + 1;
end

x2 = x1 + eps / 10;
f2 = f(x2);
evals = evals + 1;
if f1 < f2 then
    a = x1;
else
    b = x2;
end

x_opt = (a + b) / 2;
f_max = f(x_opt);
mprintf("Метод Фибоначчи: x_max = %.4f, f(x_max) = %.4f, число N = %d, вычислений = %d\n", x_opt, f_max, N, evals);
