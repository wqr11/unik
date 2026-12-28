using System;
using System.IO;

class ThreeArrays
{
    private double[] a, b, c;

    public ThreeArrays(int n1, int n2, int n3)
    {
        a = new double[n1];
        b = new double[n2];
        c = new double[n3];

        double x = -3.0, dx = 0.4;
        for (int i = 0; i < n1; i++, x += dx)
        {
            try
            {
                double arg = (x - 1) * (x + 1);

                if (arg <= 0)
                {
                    throw new ArithmeticException("Аргумент log(a,b) не может быть <= 0");
                }

                a[i] = Math.Log(arg);
            }
            catch
            {
                a[i] = 0;
            }
        }

        var rand = new Random();
        for (int i = 0; i < n2; i++)
        {
            b[i] = rand.Next(-5, 6); // отрицательные, нули и положительные
        }

        for (int i = 0; i < n3; i++)
        {
            try
            {
                double num = a[i + 1];
                double den = b[i - 1];

                if (den == 0)
                {
                    throw new DivideByZeroException("Деление на ноль");
                }

                double val = num / den;

                if (val < 0)
                {
                    throw new ArithmeticException("Корень из отрицательного");
                }

                c[i] = Math.Sqrt(val);
            }

            catch (Exception ex)
            {
                Console.WriteLine($"c[{i}]: {ex.Message}");
                c[i] = 0;
            }
        }
    }

    public void SaveAndPrint(string outPath)
    {
        string text =
            $"a: {string.Join(" ", Array.ConvertAll(a, x => x.ToString("F2")))}\n" +
            $"b: {string.Join(" ", b)}\n" +
            $"c: {string.Join(" ", Array.ConvertAll(c, x => x.ToString("F2")))}";

        Console.WriteLine(text);
        try
        {
            File.WriteAllText(outPath, text);
        }
        catch (Exception ex)
        {
            Console.WriteLine($"Ошибка записи: {ex.Message}");
        }
    }
}

class Program
{
    public static void Main(string[] args)
    {
        ThreeArrays task = new(21, 10, 12); // x от -3 до 5 с шагом 0.4 -> 21 элемент\

        task.SaveAndPrint("out3.txt");
    }
}
