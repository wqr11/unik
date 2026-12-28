using System;

class IntArrayBox
{
    private int[] arr;

    public IntArrayBox(int n)
    {
        if (n < 0)
        {
            n = 0;
        }
        arr = new int[n];
        for (int i = 0; i < n; i++)
        {
            Console.Write($"arr[{i}] = ");
            string? s = Console.ReadLine();
            arr[i] = int.TryParse(s, out int val) ? val : 0;
        }
    }

    public IntArrayBox(string line)
    {
        string[] parts = line.Split(':', StringSplitOptions.RemoveEmptyEntries);
        int n = parts.Length;
        arr = new int[n];
        for (int i = 0; i < n; i++)
        {
            arr[i] = int.TryParse(parts[i].Trim(), out int val) ? val : 0;
        }
    }

    public int OddCount
    {
        get
        {
            int count = 0;
            for (int i = 0; i < arr.Length; i++)
            {
                if (arr[i] % 2 != 0)
                {
                    count++;
                }
            }
            return count;
        }
    }

    public void Print()
    {
        for (int i = 0; i < arr.Length; i++)
        {
            Console.Write(arr[i] + " ");
        }
        Console.WriteLine();
    }

    public int SumAbsBeforeLastOdd()
    {
        bool wasOdd = false;
        int sum = 0;

        for (int i = arr.Length - 1; i >= 0; i--)
        {
            if (wasOdd)
            {
                sum += Math.Abs(arr[i]);
            }

            if (arr[i] % 2 != 0)
            {
                wasOdd = true;
            }
        }

        return sum;
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Console.Write("Введите размер массива: ");
        int n = int.TryParse(Console.ReadLine(), out int size) ? size : 0;
        IntArrayBox box1 = new(n);

        Console.Write("Массив 1: ");
        box1.Print();

        Console.WriteLine($"Нечётных: {box1.OddCount}");
        Console.WriteLine($"Сумма модулей до последнего нечётного: {box1.SumAbsBeforeLastOdd()}");

        string data = "4:-7:2:9:-3:8";
        IntArrayBox box2 = new(data);

        Console.Write("\nМассив 2: ");
        box2.Print();

        Console.WriteLine($"Нечётных: {box2.OddCount}");
        Console.WriteLine($"Сумма модулей до последнего нечётного: {box2.SumAbsBeforeLastOdd()}");

        return 0;
    }
}
