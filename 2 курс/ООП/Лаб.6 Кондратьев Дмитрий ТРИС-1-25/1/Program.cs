using System;
using System.Collections.Generic;

interface IQuadrangle : ICloneable, IComparable
{
    string Style { get; }
    double Square();
    double[] Diag();
}

class Par : IQuadrangle
{
    private double a = 1;
    private double b = 1;
    private double angleDeg = 90;

    public double A
    {
        get { return a; }
        set { a = value; }
    }

    public double B
    {
        get { return b; }
        set { b = value; }
    }

    public double AngleDeg
    {
        get { return angleDeg; }
        set { angleDeg = value; }
    }

    public string Style
    {
        get { return "Параллелограмм"; }
    }

    public Par() { }

    public Par(double a, double b, double angleDeg)
    {
        this.a = a;
        this.b = b;
        this.angleDeg = angleDeg;
    }

    public double Square()
    {
        double rad = angleDeg * Math.PI / 180.0;
        return a * b * Math.Sin(rad);
    }

    public double[] Diag()
    {
        double rad = angleDeg * Math.PI / 180.0;
        double d1 = Math.Sqrt(a * a + b * b + 2 * a * b * Math.Cos(rad));
        double d2 = Math.Sqrt(a * a + b * b - 2 * a * b * Math.Cos(rad));
        return new double[] { d1, d2 };
    }

    public object Clone()
    {
        return new Par(a, b, angleDeg);
    }

    public int CompareTo(object? obj)
    {
        if (obj is Par other)
        {
            return Square().CompareTo(other.Square());
        }
        throw new ArgumentException("Невозможно сравнить два объекта");
    }

    public override string ToString()
    {
        double[] d = Diag();
        return $"{Style}: a={a:F2}, b={b:F2}, угол={angleDeg:F1}, S={Square():F2}, d1={d[0]:F2}, d2={d[1]:F2}";
    }
}

class Rhombus : IQuadrangle
{
    private double side = 1;
    private double angleDeg = 90;

    public double Side
    {
        get { return side; }
        set { side = value; }
    }

    public double AngleDeg
    {
        get { return angleDeg; }
        set { angleDeg = value; }
    }

    public string Style
    {
        get { return "Ромб"; }
    }

    public Rhombus() { }

    public Rhombus(double side, double angleDeg)
    {
        this.side = side;
        this.angleDeg = angleDeg;
    }

    public double Square()
    {
        double rad = angleDeg * Math.PI / 180.0;
        return side * side * Math.Sin(rad);
    }

    public double[] Diag()
    {
        double rad = angleDeg * Math.PI / 180.0;
        double d1 = side * Math.Sqrt(2 + 2 * Math.Cos(rad));
        double d2 = side * Math.Sqrt(2 - 2 * Math.Cos(rad));
        return new double[] { d1, d2 };
    }

    public object Clone()
    {
        return new Rhombus(side, angleDeg);
    }

    public int CompareTo(object? obj)
    {
        if (obj is Rhombus other)
        {
            return Square().CompareTo(other.Square());
        }
        throw new ArgumentException("Невозможно сравнить два объекта");
    }

    public override string ToString()
    {
        double[] d = Diag();
        return $"{Style}: сторона={side:F2}, угол={angleDeg:F1}, S={Square():F2}, d1={d[0]:F2}, d2={d[1]:F2}";
    }
}

class ParAngleComparer : IComparer<Par>
{
    public int Compare(Par? x, Par? y)
    {
        if (x == null && y == null)
        {
            return 0;
        }
        if (x == null)
        {
            return -1;
        }
        if (y == null)
        {
            return 1;
        }
        return x.AngleDeg.CompareTo(y.AngleDeg);
    }
}

class RhombusComparer : IComparer<Rhombus>
{
    private bool ascending;

    public RhombusComparer(bool ascending)
    {
        this.ascending = ascending;
    }

    public int Compare(Rhombus? x, Rhombus? y)
    {
        if (x == null && y == null)
        {
            return 0;
        }
        if (x == null)
        {
            return -1;
        }
        if (y == null)
        {
            return 1;
        }
        int res = x.Side.CompareTo(y.Side);
        return ascending ? res : -res;
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Par[] pars = new Par[]
        {
            new Par(6, 4, 60),
            new Par(3, 5, 30),
            new Par(8, 2, 90)
        };

        Console.WriteLine("Массив параллелограммов:");
        for (int i = 0; i < pars.Length; i++)
        {
            Console.WriteLine(pars[i].ToString());
        }

        Array.Sort(pars);
        Console.WriteLine("\nСортировка параллелограммов по площади (IComparable):");
        for (int i = 0; i < pars.Length; i++)
        {
            Console.WriteLine(pars[i].ToString());
        }

        Array.Sort(pars, new ParAngleComparer());
        Console.WriteLine("\nСортировка параллелограммов по углу (IComparer):");
        for (int i = 0; i < pars.Length; i++)
        {
            Console.WriteLine(pars[i].ToString());
        }

        Rhombus[] rhombuses = new Rhombus[]
        {
            new Rhombus(5, 60),
            new Rhombus(2, 45),
            new Rhombus(9, 120)
        };

        Console.WriteLine("\nМассив ромбов:");
        for (int i = 0; i < rhombuses.Length; i++)
        {
            Console.WriteLine(rhombuses[i].ToString());
        }

        Array.Sort(rhombuses, new RhombusComparer(true));
        Console.WriteLine("\nСортировка ромбов по возрастанию стороны (IComparer):");
        for (int i = 0; i < rhombuses.Length; i++)
        {
            Console.WriteLine(rhombuses[i].ToString());
        }

        Array.Sort(rhombuses, new RhombusComparer(false));
        Console.WriteLine("\nСортировка ромбов по убыванию стороны (IComparer):");
        for (int i = 0; i < rhombuses.Length; i++)
        {
            Console.WriteLine(rhombuses[i].ToString());
        }

        List<Rhombus> list = new List<Rhombus>();
        for (int i = 0; i < rhombuses.Length; i++)
        {
            list.Add((Rhombus)rhombuses[i].Clone());
        }

        list.Sort(new RhombusComparer(true));
        Console.WriteLine("\nСписок ромбов по возрастанию:");
        for (int i = 0; i < list.Count; i++)
        {
            Console.WriteLine(list[i].ToString());
        }

        list.Sort(new RhombusComparer(false));
        Console.WriteLine("\nСписок ромбов по убыванию:");
        for (int i = 0; i < list.Count; i++)
        {
            Console.WriteLine(list[i].ToString());
        }

        return 0;
    }
}
