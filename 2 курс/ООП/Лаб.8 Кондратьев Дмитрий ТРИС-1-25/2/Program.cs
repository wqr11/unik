using System;

abstract class Press
{
    protected string title;
    protected double price;

    public string Title
    {
        get { return title; }
        set { title = value; }
    }

    public double Price
    {
        get { return price; }
        set { price = value; }
    }

    public Press(string title)
    {
        this.title = title;
        this.price = 0;
    }

    public abstract void SetPrice();

    public abstract string Info();

    public void Print()
    {
        Console.WriteLine(Info());
    }
}

class Magazine : Press
{
    private bool isGlossy;
    private int issuesPerYear;

    public Magazine(string title, bool isGlossy, int issuesPerYear) : base(title)
    {
        this.isGlossy = isGlossy;
        this.issuesPerYear = issuesPerYear;
    }

    public override void SetPrice()
    {
        double basePrice = isGlossy ? 250 : 120;
        if (issuesPerYear >= 12)
        {
            price = basePrice * 0.9;
        }
        else
        {
            price = basePrice;
        }
    }

    public override string Info()
    {
        string glossyText = isGlossy ? "глянцевый" : "обычный";
        return $"Журнал: {title}, {glossyText}, номеров/год: {issuesPerYear}, цена: {price:F2}";
    }
}

class Book : Press
{
    private string author;
    private int pages;
    private string coverType;

    public Book(string title, string author, int pages, string coverType) : base(title)
    {
        this.author = author;
        this.pages = pages;
        this.coverType = coverType;
    }

    public override void SetPrice()
    {
        double coverAdd = coverType == "твердая" ? 200 : 80;
        price = pages * 1.5 + coverAdd;
    }

    public override string Info()
    {
        return $"Книга: {title}, автор: {author}, стр.: {pages}, обложка: {coverType}, цена: {price:F2}";
    }
}

class Newspaper : Press
{
    private int timesPerMonth; // периодичность (кол-во раз в месяц)
    private int pages;
    private string format;

    public Newspaper(string title, int timesPerMonth, int pages, string format) : base(title)
    {
        if (timesPerMonth <= 0)
        {
            this.timesPerMonth = 1;
        }
        this.timesPerMonth = timesPerMonth;
        this.pages = pages;
        this.format = format;
    }

    public override void SetPrice()
    {
        double koef = format == "цифровая" ? 0.5 : 1.0;
        price = (this.timesPerMonth / 4) * pages * 3.0 * koef;
    }

    public override string Info()
    {
        return $"Газета: {title}, периодичность: {timesPerMonth} р. в мес., стр.: {pages}, формат: {format}, цена: {price:F2}";
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Random rand = new();

        Console.WriteLine("===== Первый вариант =====");

        Press[] items = new Press[6] {
            new Magazine("Мир науки", rand.Next(2) == 1, rand.Next(4, 25)),
            new Magazine("Техника", rand.Next(2) == 1, rand.Next(4, 25)),
            new Book("Алгоритмы", "Иванов", rand.Next(150, 600), rand.Next(2) == 1 ? "твердая" : "мягкая"),
            new Book("ООП на C#", "Петров", rand.Next(150, 600), rand.Next(2) == 1 ? "твердая" : "мягкая"),
            new Newspaper("Ведомости", 4, rand.Next(8, 33), rand.Next(2) == 1 ? "печатная" : "цифровая"),
            new Newspaper("Город", 30, rand.Next(8, 33), rand.Next(2) == 1 ? "печатная" : "цифровая"),
        };

        for (int i = 0; i < items.Length; i++)
        {
            items[i].SetPrice();
            items[i].Print();
        }

        Console.WriteLine();

        Console.WriteLine("===== Второй вариант =====");

        Press current;
        for (int i = 0; i < 6; i++)
        {
            int kind = i / 2;
            if (kind == 0)
            {
                current = new Magazine($"Журнал {i + 1}", rand.Next(2) == 1, rand.Next(6, 25));
            }
            else if (kind == 1)
            {
                current = new Book($"Книга {i + 1}", "Автор", rand.Next(120, 500), rand.Next(2) == 1 ? "твердая" : "мягкая");
            }
            else
            {
                current = new Newspaper($"Газета {i + 1}", 4, rand.Next(8, 25), rand.Next(2) == 1 ? "печатная" : "цифровая");
            }

            current.SetPrice();
            current.Print();
        }

        return 0;
    }
}
