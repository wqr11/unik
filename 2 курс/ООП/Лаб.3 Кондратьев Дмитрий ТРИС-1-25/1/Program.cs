using System;
using System.Collections.Generic;
using System.Linq;

class Vector
{
    private List<int> elements = [];

    public Vector() { }

    public Vector(int[] _els)
    {
        elements = new List<int>(_els);
    }

    public Vector(List<int> _els)
    {
        elements = new List<int>(_els);
    }

    public int Length
    {
        get => elements.Count;
    }

    public int this[int i]
    {
        get => elements[i];
        set => elements[i] = value;
    }

    public Vector ModByScalar(int x)
    {
        if (x == 0)
        {
            throw new DivideByZeroException("Деление на ноль");
        }

        return new Vector(elements.Select(val => val % x).ToList());
    }

    public static Vector operator %(Vector v, int x) => v.ModByScalar(x);

    public static Vector operator +(Vector a, Vector b)
    {
        if (a.elements.Count != b.elements.Count)
        {
            throw new ArgumentException("Размеры векторов не совпадают");
        }

        var res = new List<int>(a.elements.Count);

        for (int i = 0; i < a.elements.Count; i++)
        {
            res.Add(a.elements[i] + b.elements[i]);
        }

        return new Vector(res);
    }

    public static Vector operator -(Vector a, Vector b)
    {
        if (a.elements.Count != b.elements.Count)
            throw new ArgumentException("Размеры векторов не совпадают");

        var res = new List<int>(a.elements.Count);

        for (int i = 0; i < a.elements.Count; i++)
        {
            res.Add(a.elements[i] - b.elements[i]);
        }

        return new Vector(res);
    }

    public static bool operator ==(Vector? a, Vector? b)
    {
        if (object.ReferenceEquals(a, b))
        {
            return true;
        }

        if (a is null || b is null)
        {
            return false;
        }

        return a.elements.SequenceEqual(b.elements);
    }

    public static bool operator !=(Vector? a, Vector? b) => !(a == b);

    public override bool Equals(object? obj) => obj is Vector v && this == v;

    public override int GetHashCode()
    {
        HashCode hc = new();
        foreach (int x in elements)
        {
            hc.Add(x);
        }
        return hc.ToHashCode();
    }

    public void Print()
    {
        Console.WriteLine($"[{string.Join(", ", elements)}]");
    }
}

class Program
{
    public static void Main(string[] args)
    {
        Vector v1 = new(new int[] { 10, 15, 22, 7 });
        Vector v2 = new(new List<int> { 1, 2, 3, 4 });

        Console.Write("v1: ");
        v1.Print();

        Console.Write("v2: ");
        v2.Print();

        Console.Write("v1 % 3: ");
        (v1 % 3).Print();

        Console.Write("v1 + v2: ");
        (v1 + v2).Print();

        Console.Write("v1 - v2: ");
        (v1 - v2).Print();

        Console.WriteLine($"Длина: {v1.Length}, v1[1]: {v1[1]}");
        v1[1] = 99;

        Console.Write("v1 после v1[1]=99: ");
        v1.Print();

        Console.WriteLine($"v1 == v2: {v1 == v2}");
    }
}
