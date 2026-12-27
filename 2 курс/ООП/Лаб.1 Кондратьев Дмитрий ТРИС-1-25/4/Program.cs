using System;
using System.Numerics;

class BinaryString
{
    private string bits = "0";

    public BinaryString()
    {
        this.bits = "0";
    }

    public BinaryString(string value)
    {
        Value = value;
    }

    public string Value
    {
        get => this.bits;
        set
        {
            if (!TryNormalizeBinary(value, out string normalized))
            {
                Console.WriteLine($"Ошибка: '{value}' не является корректным двоичным числом. Оставлено значение '{this.bits}'.");
                return;
            }

            this.bits = normalized;
        }
    }

    public int BitLength
    {
        get => this.bits.Length;
    }

    public static BinaryString Add(BinaryString a, BinaryString b)
    {
        BigInteger sum = ToBigInteger(a.bits) + ToBigInteger(b.bits);
        return new BinaryString(sum.ToString());
    }

    public static BinaryString Subtract(BinaryString a, BinaryString b)
    {
        BigInteger diff = ToBigInteger(a.bits) - ToBigInteger(b.bits);
        if (diff < 0)
        {
            Console.WriteLine("Ошибка: результат вычитания отрицательный, класс хранит только неотрицательное двоичное число. Возвращён 0.");
            return new BinaryString("0");
        }

        return new BinaryString(diff.ToString());
    }

    public static BinaryString Multiply(BinaryString a, BinaryString b)
    {
        BigInteger prod = ToBigInteger(a.bits) * ToBigInteger(b.bits);
        return new BinaryString(prod.ToString());
    }

    public static BinaryString Divide(BinaryString a, BinaryString b)
    {
        BigInteger divisor = ToBigInteger(b.bits);
        if (divisor == 0)
        {
            Console.WriteLine("Ошибка: деление на ноль. Возвращён 0.");
            return new BinaryString("0");
        }

        BigInteger res = ToBigInteger(a.bits) / divisor;
        return new BinaryString(res.ToString());
    }

    public static BinaryString operator +(BinaryString a, BinaryString b) => Add(a, b);
    public static BinaryString operator -(BinaryString a, BinaryString b) => Subtract(a, b);
    public static BinaryString operator *(BinaryString a, BinaryString b) => Multiply(a, b);
    public static BinaryString operator /(BinaryString a, BinaryString b) => Divide(a, b);

    public void Print()
    {
        Console.WriteLine($"Binary = {this.Value}");
        Console.WriteLine($"BitLength = {this.BitLength}");
        Console.WriteLine($"Decimal = {ToBigInteger(this.bits)}");
        Console.WriteLine("==========");
    }

    private static bool TryNormalizeBinary(string? input, out string normalized)
    {
        normalized = "0";
        if (string.IsNullOrWhiteSpace(input))
        {
            return false;
        }

        string trimmed = input.Trim();
        foreach (char c in trimmed)
        {
            if (c != '0' && c != '1')
            {
                return false;
            }
        }

        normalized = trimmed.TrimStart('0');
        if (normalized.Length == 0)
        {
            normalized = "0";
        }

        return true;
    }

    private static BigInteger ToBigInteger(string binary)
    {
        BigInteger result = BigInteger.Zero;
        foreach (char c in binary)
        {
            result <<= 1;
            if (c == '1')
            {
                result += 1;
            }
        }
        return result;
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Console.WriteLine("(1) Конструктор по умолчанию и с параметрами");
        BinaryString emptyBin = new();
        BinaryString a = new("10110"); // 22
        BinaryString b = new("00110"); // 6
        emptyBin.Print();
        a.Print();
        b.Print();

        Console.WriteLine("(2) Проверка некорректного значения");
        BinaryString invalid = new("10210");
        invalid.Print();
        invalid.Value = "abc";
        invalid.Print();

        Console.WriteLine("(3) Арифметические операции");
        Console.WriteLine("a + b:");
        (a + b).Print();

        Console.WriteLine("a - b:");
        (a - b).Print();

        Console.WriteLine("b - a (ошибка отрицательного результата):");
        (b - a).Print();

        Console.WriteLine("a * b:");
        (a * b).Print();

        Console.WriteLine("a / b:");
        (a / b).Print();

        Console.WriteLine("a / 0 (ошибка деления на ноль):");
        (a / emptyBin).Print();

        return 0;
    }
}
