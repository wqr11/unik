// Определяем функции варианта 13
function y = fa(x)
    y = x .* log(x + 1) / log(3) - 2;
endfunction

function y = fb(x)
    y = ((x - 1) .^ 2) .* log10(x + 11) - 1;
endfunction

// Строим график уравнения а)
xa = linspace(-0.98, 3.0, 500);
scf(1);
clf();
plot(xa, fa(xa), 'b', 'LineWidth', 2);
plot(xa, zeros(xa), 'k--');
gca().data_bounds = [-1, -3; 3, 3];
xgrid();
title("Уравнение а): интервалы изоляции [-0.95; -0.9] и [1.4; 2.4]");
xlabel("x");
ylabel("f_a(x)");

// Строим график уравнения б)
xb = linspace(-10.5, 3.0, 500);
scf(2);
clf();
plot(xb, fb(xb), 'g', 'LineWidth', 2);
plot(xb, zeros(xb), 'k--');
gca().data_bounds = [-10.5, -3; 3, 5];
xgrid();
title("Уравнение б): интервалы изоляции [-10.1; -9.8], [0; 0.5], [1.5; 2.0]");
xlabel("x");
ylabel("f_b(x)");
