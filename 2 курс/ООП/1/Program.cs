using System;

class Point
{
    private double _x;
    private double _y;

    public Point()
    {
        _x = 0;
        _y = 0;
    }

    public Point(double x, double y)
    {
        _x = x;
        _y = y;
    }

    public Point NewK(double x, double y)
    {
        _x = x;
        _y = y;
        return this;
    }

    public static void Print()
    {
        Console.WriteLine("Point: {x}, {y}");
    }

    public double Dist()
    {
        return _x * _x + _y * _y;
    }

    public double Fourth()
    {
        if (_x > 0)
        {
            if (_y > 0)
            {
                return "I";
            }
            else
            {
                return "IV";
            }
        }
        else
        {
            if (_y > 0)
            {
                return "II";
            }
            else
            {
                return "III";
            }
        }
    }
}

class Program
{
    public static int Main(string[] args)
    {

        Point p1 = new();
        Point p2 = new(2.0, 5.2);

        Console.WriteLine("p1 fourth: {p1.Fourth()}");

        return 0;
    }
}
