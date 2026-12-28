using System;

class Parall
{
    private double a;
    private double b;
    private double c;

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

    public double C
    {
        get { return c; }
        set { c = value; }
    }

    public Parall(Random rand)
    {
        a = rand.Next(1, 11);
        b = rand.Next(1, 11);
        c = rand.Next(1, 11);
    }

    protected Parall(double side)
    {
        a = side;
        b = side;
        c = side;
    }

    public virtual double Sqr()
    {
        return 2 * (a * b + b * c + a * c);
    }

    public virtual double V()
    {
        return a * b * c;
    }

    public virtual void Print()
    {
        Console.WriteLine($"Параллелепипед: a={a}, b={b}, c={c}, S={Sqr():F2}, V={V():F2}");
    }
}

class Kub : Parall
{
    public Kub(Random rand) : base(rand.Next(1, 11))
    {
    }

    public override double Sqr()
    {
        return 6 * A * A;
    }

    public override double V()
    {
        return A * A * A;
    }

    public override void Print()
    {
        Console.WriteLine($"Куб: сторона={A}, S={Sqr():F2}, V={V():F2}");
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Random rand = new(13);

        Parall[] shapes = new Parall[5]{
            new Parall(rand),
            new Parall(rand),
            new Kub(rand),
            new Kub(rand),
            new Kub(rand),
        };

        for (int i = 0; i < shapes.Length; i++)
        {
            shapes[i].Print();
            Console.WriteLine($"    Sqr()={shapes[i].Sqr():F2}, V()={shapes[i].V():F2}");
            Console.WriteLine("=====");
        }

        return 0;
    }
}
