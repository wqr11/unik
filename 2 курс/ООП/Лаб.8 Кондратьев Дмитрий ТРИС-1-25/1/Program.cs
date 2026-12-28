using System;

abstract class Lines
{
    protected double a;
    protected double b;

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

    public abstract ConsoleColor Cv { get; set; }

    public Lines(double a, double b)
    {
        this.a = a;
        this.b = b;
    }

    public abstract bool F(double x, double y);

    public void Print()
    {
        ConsoleColor old = Console.ForegroundColor;
        Console.ForegroundColor = Cv;
        Console.WriteLine(ToString());
        Console.ForegroundColor = old;
    }
}

class StraightLine : Lines
{
    protected double c;
    private ConsoleColor cv = ConsoleColor.Yellow;

    public double C
    {
        get { return c; }
        set { c = value; }
    }

    public override ConsoleColor Cv
    {
        get { return cv; }
        set { cv = value; }
    }

    public StraightLine(double a, double b, double c) : base(a, b)
    {
        this.c = c;
    }

    public override bool F(double x, double y)
    {
        return Math.Abs(a * x + b * y + c) < 1e-6;
    }

    public override string ToString()
    {
        return $"Прямая: {a}x + {b}y + {c} = 0";
    }
}

class Ellipse : Lines
{
    private ConsoleColor cv = ConsoleColor.Green;

    public override ConsoleColor Cv
    {
        get { return cv; }
        set { cv = value; }
    }

    public Ellipse(double a, double b) : base(a, b)
    {
    }

    public override bool F(double x, double y)
    {
        if (a == 0 || b == 0)
        {
            return false;
        }
        double val = (x * x) / (a * a) + (y * y) / (b * b);
        return Math.Abs(val - 1.0) < 1e-3;
    }

    public override string ToString()
    {
        return $"Эллипс: x^2/{a}^2 + y^2/{b}^2 = 1";
    }
}

class Hyperbola : Lines
{
    private ConsoleColor cv = ConsoleColor.Cyan;

    public override ConsoleColor Cv
    {
        get { return cv; }
        set { cv = value; }
    }

    public Hyperbola(double a, double b) : base(a, b)
    {
    }

    public override bool F(double x, double y)
    {
        if (a == 0 || b == 0)
        {
            return false;
        }
        double val = (x * x) / (a * a) - (y * y) / (b * b);
        return Math.Abs(val - 1.0) < 1e-3;
    }

    public override string ToString()
    {
        return $"Гипербола: x^2/{a}^2 - y^2/{b}^2 = 1";
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Random rand = new();
        Lines? line = null;

        for (int i = 0; i < 6; i++)
        {
            double a = rand.Next(1, 6);
            double b = rand.Next(1, 6);
            double c = rand.Next(-5, 6);
            double x = rand.Next(-3, 4);
            double y = rand.Next(-3, 4);

            int kind = i % 3;
            if (kind == 0)
            {
                line = new StraightLine(a, b, c);
            }
            else if (kind == 1)
            {
                line = new Ellipse(a, b);
            }
            else
            {
                line = new Hyperbola(a, b);
            }

            Console.WriteLine($"A={line.A}, B={line.B}, Cv={line.Cv}");
            line.Print();
            Console.WriteLine($"Точка ({x}, {y}) на линии: {line.F(x, y)}\n");
        }

        return 0;
    }
}
