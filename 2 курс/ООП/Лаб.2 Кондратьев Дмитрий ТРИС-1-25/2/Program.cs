using System;
using System.Globalization;
using System.IO;

class MatrixHandle
{
    private double[,] matrix = new double[4, 4];

    public void ReadFromFile(string filepath)
    {
        try
        {
            string[] lines = File.ReadAllLines(filepath);
            if (lines.Length != 4)
            {
                throw new InvalidDataException("Нужно 4 строки");
            }

            for (int i = 0; i < 4; i++)
            {
                string[] parts = lines[i].Split(' ', StringSplitOptions.RemoveEmptyEntries);
                if (parts.Length != 4)
                {
                    throw new InvalidDataException("Нужно 4 столбца");
                }

                for (int j = 0; j < 4; j++)
                {
                    matrix[i, j] = double.Parse(parts[j], CultureInfo.InvariantCulture);
                }
            }
        }
        catch (Exception e)
        {
            Console.WriteLine($"Ошибка чтения: {e.Message}");
        }
    }

    public void ProcessAndWrite(string outpath)
    {
        double prod = 1;
        bool found = false;

        for (int i = 1; i < 4; i++)
        {
            for (int j = 0; j < i; j++)
            {
                if (matrix[i, j] > 0)
                {
                    prod *= matrix[i, j];
                    found = true;
                }
            }
        }

        string output = "Матрица:\n";
        for (int i = 0; i < 4; i++)
        {
            for (int j = 0; j < 4; j++)
            {
                output += matrix[i, j] + " ";
            }
            output += "\n";
        }

        if (found)
        {
            output += $"Произведение = {prod}";
        }
        else
        {
            output += "Ниже основной диалонали нет положительных элементов";
        }

        try
        {
            File.WriteAllText(outpath, output);
            Console.WriteLine(output);
        }
        catch (Exception e)
        {
            Console.WriteLine($"Ошибка записи: {e.Message}");
        }
    }
}

class Program
{
    public static int Main(string[] args)
    {
        // Предварительная запись в файл
        File.WriteAllLines("in2.txt", [
            "1    0    92   2.2",
            "2    2    5.2 -2.3",
            "3.2 -15.2 4.4  4.0",
            "1.2  2    0    9"
        ]);

        MatrixHandle m = new();
        m.ReadFromFile("in2.txt");
        m.ProcessAndWrite("out2.txt");

        return 0;
    }
}
