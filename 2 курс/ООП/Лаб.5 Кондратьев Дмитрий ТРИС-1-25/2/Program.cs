using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Text;

struct PRODUCT
{
    public string name;
    public string shop;
    public double price;

    public override string ToString()
    {
        return $"Товар: {name}, магазин: {shop}, цена: {price:F2} руб.";
    }
}

class PRICE
{
    private List<PRODUCT> products = [];

    public void LoadFromFile(string path, int count = 7)
    {
        string[] lines = File.ReadAllLines(path);
        int limit = Math.Min(count, lines.Length);

        for (int i = 0; i < limit; i++)
        {
            string[] parts = lines[i].Split(';', StringSplitOptions.TrimEntries);
            if (parts.Length < 3)
            {
                continue;
            }

            PRODUCT p = new PRODUCT
            {
                name = parts[0],
                shop = parts[1],
                price = double.Parse(parts[2], CultureInfo.InvariantCulture)
            };

            products.Add(p);
        }
    }

    public PRODUCT this[string productName]
    {
        get
        {
            foreach (PRODUCT p in products)
            {
                if (p.name == productName)
                    return p;
            }
            throw new KeyNotFoundException($"Товар '{productName}' не найден");
        }
    }

    public static PRICE operator +(PRICE priceList, PRODUCT product)
    {
        priceList.products.Add(product);
        return priceList;
    }

    public static PRICE operator -(PRICE priceList, string productName)
    {
        priceList.products.RemoveAll(p => p.name == productName);
        return priceList;
    }

    public void SaveToFile(string path)
    {
        List<string> lines = new List<string>();
        foreach (PRODUCT p in products)
        {
            lines.Add($"{p.name};{p.shop};{p.price.ToString(CultureInfo.InvariantCulture)}");
        }
        File.WriteAllLines(path, lines);
    }

    public void SortByName()
    {
        products.Sort((a, b) => string.Compare(a.name, b.name, StringComparison.OrdinalIgnoreCase));
    }

    public void SortByPrice()
    {
        products.Sort((a, b) => a.price.CompareTo(b.price));
    }

    public void PrintByShop(string shopName)
    {
        bool found = false;
        foreach (PRODUCT p in products)
        {
            if (string.Equals(p.shop, shopName, StringComparison.OrdinalIgnoreCase))
            {
                Console.WriteLine(p.ToString());
                found = true;
            }
        }
        if (!found)
        {
            Console.WriteLine("Товаров в этом магазине нет");
        }
    }

    public override string ToString()
    {
        StringBuilder sb = new();
        foreach (PRODUCT p in products)
        {
            sb.AppendLine(p.ToString());
        }
        return sb.ToString();
    }
}

class Program
{
    public static int Main(string[] args)
    {
        string path = "products.txt";
        if (!File.Exists(path))
        {
            File.WriteAllLines(path, new[]
            {
                "Хлеб;Пятёрочка;50",
                "Молоко;Магнит;85",
                "Сыр;Лента;320",
                "Кофе;Пятёрочка;450",
                "Чай;Магнит;160",
                "Масло;Лента;210",
                "Сахар;Пятёрочка;75"
            });
        }

        PRICE list = new();
        bool run = true;

        while (run)
        {
            Console.WriteLine("\n1 - загрузить 7 из файла\n2 - показать все\n3 - найти по названию\n4 - добавить (+)\n5 - удалить по названию (-)\n6 - сортировка по названию\n7 - сортировка по цене\n8 - товары магазина\n0 - выход");
            Console.Write("Выбор: ");
            if (!int.TryParse(Console.ReadLine(), out int cmd))
            {
                Console.WriteLine("Некорректный ввод");
                continue;
            }

            switch (cmd)
            {
                case 0:
                    run = false;
                    break;
                case 1:
                    list.LoadFromFile(path, 7);
                    Console.WriteLine("Загружено");
                    break;
                case 2:
                    Console.WriteLine(list.ToString());
                    break;
                case 3:
                    Console.Write("Название: ");
                    string search = Console.ReadLine() ?? "";
                    try
                    {
                        Console.WriteLine(list[search].ToString());
                    }
                    catch (Exception ex)
                    {
                        Console.WriteLine(ex.Message);
                    }
                    break;
                case 4:
                    PRODUCT p = new();
                    Console.Write("Название: "); p.name = Console.ReadLine() ?? "";
                    Console.Write("Магазин: "); p.shop = Console.ReadLine() ?? "";
                    Console.Write("Цена: "); p.price = double.TryParse(Console.ReadLine(), out double pr) ? pr : 0;
                    list += p;
                    list.SaveToFile(path);
                    break;
                case 5:
                    Console.Write("Название для удаления: ");
                    string del = Console.ReadLine() ?? "";
                    list -= del;
                    list.SaveToFile(path);
                    break;
                case 6:
                    list.SortByName();
                    Console.WriteLine("Отсортировано по названию");
                    break;
                case 7:
                    list.SortByPrice();
                    Console.WriteLine("Отсортировано по цене");
                    break;
                case 8:
                    Console.Write("Магазин: ");
                    list.PrintByShop(Console.ReadLine() ?? "");
                    break;
                default:
                    Console.WriteLine("Нет такого пункта");
                    break;
            }
        }

        return 0;
    }
}
