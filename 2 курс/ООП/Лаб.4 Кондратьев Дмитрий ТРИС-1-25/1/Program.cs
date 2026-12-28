using System;

class University
{
    private int enrolled;
    private int graduated;

    public int Enrolled
    {
        get { return enrolled; }
        set { enrolled = value; }
    }

    public int Graduated
    {
        get { return graduated; }
        set { graduated = value; }
    }

    public University(Random rand)
    {
        enrolled = rand.Next(100, 501);
        graduated = rand.Next(50, enrolled + 1);
    }

    public virtual double Q()
    {
        if (enrolled == 0)
        {
            return 0;
        }
        return (double)graduated / enrolled;
    }

    public virtual void Show()
    {
        Console.WriteLine($"ВУЗ: принято={enrolled}, окончило={graduated}, Q={Q():F3}");
    }
}

class SpecialtyUniversity : University
{
    private double p; // процент выпускников, работающих по специальности (0..100)

    public double P
    {
        get { return p; }
        set { p = value; }
    }

    public SpecialtyUniversity(Random rand) : base(rand)
    {
        p = rand.Next(30, 96);
    }

    public override double Q()
    {
        return base.Q() * p;
    }

    public override void Show()
    {
        Console.WriteLine($"ВУЗ (спец.): принято={Enrolled}, окончило={Graduated}, p={p:F1}%, Q={Q():F3}");
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Random rand = new(13);

        University[] items = new University[5]{
            new University(rand),
            new University(rand),
            new SpecialtyUniversity(rand),
            new SpecialtyUniversity(rand),
            new SpecialtyUniversity(rand),
        };

        for (int i = 0; i < items.Length; i++)
        {
            items[i].Show();
            Console.WriteLine($"    Метод Q() напрямую: {items[i].Q():F3}");
            Console.WriteLine("=====");
        }

        return 0;
    }
}
