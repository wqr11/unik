using System;
using System.Collections.Generic;

interface ITax : ICloneable, IComparable
{
    int Code { get; set; }
    int BirthYear { get; set; }
    double Income { get; set; }
    double Tax { get; set; }
    void CalculateTax(int currentYear);
}

class Ordinary : ITax
{
    private int code;
    private int birthYear;
    private double income;
    private double tax;

    public int Code
    {
        get { return code; }
        set { code = value; }
    }

    public int BirthYear
    {
        get { return birthYear; }
        set { birthYear = value; }
    }

    public double Income
    {
        get { return income; }
        set { income = value; }
    }

    public double Tax
    {
        get { return tax; }
        set { tax = value; }
    }

    public Ordinary() { }

    public Ordinary(int code, int birthYear, double income)
    {
        this.code = code;
        this.birthYear = birthYear;
        this.income = income;
        this.tax = 0;
    }

    public virtual void CalculateTax(int currentYear)
    {
        int age = currentYear - birthYear;

        if (age < 17 || income < 1000)
        {
            tax = 0;
        }
        else if (income <= 10000)
        {
            tax = income * 0.20;
        }
        else
        {
            tax = income * 0.25;
        }
    }

    public virtual object Clone()
    {
        Ordinary copy = new(code, birthYear, income);
        copy.tax = tax;
        return copy;
    }

    public int CompareTo(object? obj)
    {
        if (obj is ITax other)
        {
            return tax.CompareTo(other.Tax);
        }
        throw new ArgumentException("Невозможно сравнить два объекта");
    }

    public override string ToString()
    {
        return $"Обычный: код={code:D4}, год={birthYear}, доход={income:F2}, налог={tax:F2}";
    }
}

class Privilege : Ordinary
{
    private bool isPrivileged;

    public bool IsPrivileged
    {
        get { return isPrivileged; }
        set { isPrivileged = value; }
    }

    public Privilege() { }

    public Privilege(int code, int birthYear, double income, bool isPrivileged = true)
        : base(code, birthYear, income)
    {
        this.isPrivileged = isPrivileged;
    }

    public override void CalculateTax(int currentYear)
    {
        int age = currentYear - BirthYear;

        if (age < 17 || Income < 10000)
        {
            Tax = 0;
        }
        else if (Income <= 50000)
        {
            Tax = Income * 0.10;
        }
        else
        {
            Tax = Income * 0.20;
        }
    }

    public override object Clone()
    {
        Privilege copy = new(Code, BirthYear, Income, isPrivileged);
        copy.Tax = Tax;
        return copy;
    }

    public override string ToString()
    {
        return $"Льготник ({isPrivileged}): код={Code:D4}, год={BirthYear}, доход={Income:F2}, налог={Tax:F2}";
    }
}

class TaxComparer : IComparer<ITax>
{
    private bool ascending = true;

    public TaxComparer(bool asc)
    {
        this.ascending = asc;
    }

    public int Compare(ITax? a, ITax? b)
    {
        if (a is null && b is null)
        {
            return 0;
        }
        else if (a is null)
        {
            return -1;
        }
        else if (b is null)
        {
            return 1;
        }
        int res = a.Tax.CompareTo(b.Tax);
        return this.ascending ? res : -res;
    }
}

class Program
{
    public static int Main(string[] args)
    {
        int currentYear = DateTime.Now.Year;
        Random rand = new();

        ITax[] taxpayers = new ITax[]
        {
            new Ordinary(rand.Next(1000, 10000), rand.Next(1960, 2026), rand.Next(500, 30000)),
            new Ordinary(rand.Next(1000, 10000), rand.Next(1960, 2026), rand.Next(500, 30000)),
            new Privilege(rand.Next(1000, 10000), rand.Next(1960, 2026), rand.Next(2000, 90000), true),
            new Privilege(rand.Next(1000, 10000), rand.Next(1960, 2026), rand.Next(2000, 90000), true)
        };

        Console.WriteLine("Расчёт налогов:");
        for (int i = 0; i < taxpayers.Length; i++)
        {
            taxpayers[i].CalculateTax(currentYear);
            Console.WriteLine(taxpayers[i].ToString());
        }

        Array.Sort(taxpayers);
        Console.WriteLine("\nСортировка массива (IComparable по налогу):");
        for (int i = 0; i < taxpayers.Length; i++)
        {
            Console.WriteLine(taxpayers[i].ToString());
        }

        Array.Sort(taxpayers, new TaxComparer(true));
        Console.WriteLine("\nСортировка массива по возрастанию (IComparer):");
        for (int i = 0; i < taxpayers.Length; i++)
        {
            Console.WriteLine(taxpayers[i].ToString());
        }

        Array.Sort(taxpayers, new TaxComparer(false));
        Console.WriteLine("\nСортировка массива по убыванию (IComparer):");
        for (int i = 0; i < taxpayers.Length; i++)
        {
            Console.WriteLine(taxpayers[i].ToString());
        }

        List<ITax> list = new List<ITax>();
        for (int i = 0; i < taxpayers.Length; i++)
        {
            list.Add((ITax)taxpayers[i].Clone());
        }

        list.Sort(new TaxComparer(true));
        Console.WriteLine("\nСписок по возрастанию:");
        for (int i = 0; i < list.Count; i++)
        {
            Console.WriteLine(list[i].ToString());
        }

        list.Sort(new TaxComparer(false));
        Console.WriteLine("\nСписок по убыванию:");
        for (int i = 0; i < list.Count; i++)
        {
            Console.WriteLine(list[i].ToString());
        }

        return 0;
    }
}
