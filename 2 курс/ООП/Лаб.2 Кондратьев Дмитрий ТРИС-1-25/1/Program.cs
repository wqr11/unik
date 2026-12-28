using System;
using System.IO;
using System.Linq;
using System.Globalization;

class NumberArrayHandle
{
    private double[] numberArray = [];

    public void ReadFromFile(string filepath)
    {
        try
        {
            string text = File.ReadAllText(filepath);
            numberArray = text
                .Split(["\n", "\r", "\t", ";", " "], StringSplitOptions.RemoveEmptyEntries)
                .Select(s => double.Parse(s, CultureInfo.InvariantCulture))
                .ToArray();
        }
        catch (Exception e)
        {
            Console.WriteLine($"Не удалось прочитать файл. Ошибка: {e}");
        }
    }

    public void ProcessAndWrite(string outPath, double target)
    {
        string ratioStr;

        bool hasTarget = false;

        try
        {
            if (numberArray.Length == 0)
                throw new InvalidOperationException("Массив пуст");

            bool wasNull = false;
            bool hasBeforeNull = false;
            double minValue = numberArray[0];
            double maxBeforeNull = 0;

            foreach (double el in numberArray)
            {
                if (el == target)
                {
                    hasTarget = true;
                }

                if (el < minValue)
                {
                    minValue = el;
                }

                if (el == 0.0)
                {
                    wasNull = true;
                }

                else if (!wasNull)
                {
                    if (!hasBeforeNull || el > maxBeforeNull)
                    {
                        maxBeforeNull = el;
                        hasBeforeNull = true;
                    }
                }
            }

            if (!hasBeforeNull)
            {
                throw new InvalidOperationException("Нет элементов до первого нуля");
            }

            if (maxBeforeNull == 0.0)
            {
                throw new DivideByZeroException("Максимум до нуля равен 0");
            }

            ratioStr = (minValue / maxBeforeNull).ToString();
        }
        catch (Exception e)
        {
            ratioStr = $"Ошибка: {e.Message}";
        }

        string output =
            $"Исходный массив: {string.Join(" ", numberArray.Select(x => x.ToString()))}\n" +
            $"Отношение min / max_до_0: {ratioStr}\n" +
            $"Встречено целевое значение {target.ToString()}: {hasTarget}";

        try
        {
            File.WriteAllText(outPath, output);
            Console.WriteLine(output);
        }
        catch (Exception e)
        {
            Console.WriteLine($"Ошибка записи в файл: {e.Message}");
        }
    }
}

class Program
{
    public static int Main(string[] args)
    {
        // Предварительная запись в файл
        File.WriteAllText("input1.txt", "4.5 -2 8 0 5 10");

        var handler = new NumberArrayHandle();
        handler.ReadFromFile("input1.txt");
        handler.ProcessAndWrite("output1.txt", 5);

        return 0;
    }
}
