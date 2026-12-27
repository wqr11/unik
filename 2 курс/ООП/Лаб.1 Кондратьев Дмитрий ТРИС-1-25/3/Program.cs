using System;

class IntArrayHandle
{
    private int[] intArray = [];

    public IntArrayHandle(int n)
    {
        if (n <= 0)
        {
            Console.WriteLine("Ошибка: размерность массива должна быть больше 0. Создан массив размера 1.");
            this.intArray = new int[1];
            return;
        }

        this.intArray = new int[n];
    }

    public int[] IntArray
    {
        get => this.intArray;
    }

    public int Length
    {
        get => this.intArray.Length;
    }

    public int ScalarMultiply
    {
        set
        {
            for (int i = 0; i < this.intArray.Length; i++)
            {
                this.intArray[i] *= value;
            }
        }
    }

    public void InputFromKeyboard()
    {
        for (int i = 0; i < this.intArray.Length; i++)
        {
            while (true)
            {
                Console.Write($"Введите элемент [{i}]: ");
                string? input = Console.ReadLine();

                if (int.TryParse(input, out int number))
                {
                    this.intArray[i] = number;
                    break;
                }

                Console.WriteLine("Ошибка: введите корректное целое число.");
            }
        }
    }

    public IntArrayHandle SortAscending()
    {
        Array.Sort(this.intArray);
        return this;
    }

    public void Print()
    {
        Console.WriteLine($"Array ({Length}) = [{string.Join(", ", this.intArray)}]");
        Console.WriteLine("==========");
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Console.Write("Введите размерность массива n: ");
        int n = int.TryParse(Console.ReadLine(), out int parsedN) ? parsedN : 5;

        IntArrayHandle holder = new(n);

        Console.WriteLine("(1) Ввод элементов с клавиатуры");
        holder.InputFromKeyboard();
        holder.Print();

        Console.WriteLine("(2) Сортировка по возрастанию");
        holder.SortAscending();
        holder.Print();

        Console.WriteLine("(3) Умножение всех элементов на скаляр (только запись)");
        holder.ScalarMultiply = 3;
        holder.Print();

        Console.WriteLine($"(4) Размерность через свойство Length: {holder.Length}");

        return 0;
    }
}
