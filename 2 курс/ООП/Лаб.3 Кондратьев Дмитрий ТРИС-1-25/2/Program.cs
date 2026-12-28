using System;
using System.Collections.Generic;

class LineString
{
    private string line = "";

    public LineString() { }

    public LineString(string? value)
    {
        line = value ?? "";
    }

    public int Length
    {
        get => line.Length;
    }

    public char this[int i]
    {
        get => line[i];
    }

    public int CountDigits()
    {
        int count = 0;
        foreach (char c in line)
        {
            if (char.IsDigit(c))
            {
                count++;
            }
        }
        return count;
    }

    public void PrintUniqueChars()
    {
        Dictionary<char, int> map = new();
        foreach (char c in line)
        {
            map[c] = map.TryGetValue(c, out int n) ? n + 1 : 1;
        }

        List<char> unique = new();
        foreach (char c in line)
        {
            if (map[c] == 1)
            {
                unique.Add(c);
            }
        }

        Console.WriteLine($"Уникальные символы: {string.Join(", ", unique)}");
    }

    public void PrintLongestRun()
    {
        if (line.Length == 0)
        {
            Console.WriteLine("Самый длинный повтор: (пусто)");
            return;
        }

        int bestStart = 0;
        int bestLen = 1;
        int curStart = 0;
        int curLen = 1;

        for (int i = 1; i < line.Length; i++)
        {
            if (line[i] == line[i - 1])
            {
                curLen++;
            }
            else
            {
                if (curLen > bestLen)
                {
                    bestLen = curLen;
                    bestStart = curStart;
                }
                curStart = i;
                curLen = 1;
            }
        }

        if (curLen > bestLen)
        {
            bestLen = curLen;
            bestStart = curStart;
        }

        Console.WriteLine($"Самый длинный повтор: {line.Substring(bestStart, bestLen)}");
    }

    public bool IsPalindrome()
    {
        string clean = line.ToLowerInvariant();
        int l = 0;
        int r = clean.Length - 1;
        while (l < r)
        {
            if (clean[l] != clean[r])
            {
                return false;
            }
            l++;
            r--;
        }
        return true;
    }

    public static bool operator !(LineString s) => s.line.Length > 0;

    public static bool operator true(LineString s) => s.IsPalindrome();

    public static bool operator false(LineString s) => !s.IsPalindrome();

    public static bool operator &(LineString a, LineString b)
    {
        return string.Equals(a.line, b.line, StringComparison.OrdinalIgnoreCase);
    }

    public static implicit operator string(LineString s) => s.line;

    public static implicit operator LineString(string s) => new(s);

    public void Print()
    {
        Console.WriteLine($"\"{line}\"");
    }
}

class Program
{
    public static void Main(string[] args)
    {
        LineString s1 = new("Абба123");
        LineString s2 = new("абба123");
        LineString empty = new("");

        Console.Write("s1: ");
        s1.Print();

        Console.WriteLine($"Длина: {s1.Length}, s1[2]: {s1[2]}");
        Console.WriteLine($"Цифр: {s1.CountDigits()}");
        s1.PrintUniqueChars();
        s1.PrintLongestRun();

        Console.WriteLine($"!s1: {!s1}, !empty: {!empty}");

        if (s1)
        {
            Console.WriteLine("s1 - палиндром (true)");
        }
        else
        {
            Console.WriteLine("s1 - не палиндром (false)");
        }

        Console.WriteLine($"s1 & s2: {s1 & s2}");

        string raw = s1;
        LineString fromRaw = "level";
        Console.WriteLine($"Строка из LineString: {raw}, LineString из строки: {fromRaw}");
    }
}
