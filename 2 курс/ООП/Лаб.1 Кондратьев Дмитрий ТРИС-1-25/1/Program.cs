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

    public void Print()
    {
        Console.WriteLine($"Point: {this._x}, {this._y}");
    }

    public double Dist()
    {
        return _x * _x + _y * _y;
    }

    public string Fourth()
    {
        if (_x == 0 || _y == 0)
        {
            return "None";
        }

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
        Point p2 = new(2.0, -5.2);

        p1.Print();
        p2.Print();
        Console.WriteLine($"p1.Dist() = {p1.Dist()}");
        Console.WriteLine($"p2.Dist() = {p2.Dist()}");

        Console.WriteLine($"p1.Fourth() = {p1.Fourth()}");
        Console.WriteLine($"p2.Fourth() = {p2.Fourth()}");

        return 0;
    }
}
