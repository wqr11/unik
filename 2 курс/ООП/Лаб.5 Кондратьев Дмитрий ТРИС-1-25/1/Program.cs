using System;
using System.Text;

class Client
{
    private string name = "";
    private double money = 0;

    public Client(string name, double money)
    {
        this.name = name;
        this.money = money;
    }

    public bool MakeOrder(double orderCost)
    {
        if (orderCost <= money)
        {
            money -= orderCost;
            return true;
        }

        return false;
    }

    public override string ToString()
    {
        return $"Клиент: {name}, денег: {money:F2}";
    }
}

class Cafe
{
    private Client?[] a;

    public Cafe(int n)
    {
        a = new Client?[n];
    }

    public bool Zap(Client client)
    {
        for (int i = 0; i < a.Length; i++)
        {
            if (a[i] == null)
            {
                a[i] = client;
                return true;
            }
        }

        return false;
    }

    public void TakeOrder(int k)
    {
        if (k < 0 || k >= a.Length)
        {
            Console.WriteLine("Неверный номер места");
            return;
        }

        if (a[k] == null)
        {
            Console.WriteLine($"Место {k} пустое");
            return;
        }

        Random rand = new();
        double orderCost = rand.Next(50, 501);
        Console.WriteLine($"Место {k}: сумма заказа = {orderCost:F2}");

        if (!a[k]!.MakeOrder(orderCost))
        {
            Console.WriteLine($"Денег не хватило, клиент на месте {k} ушёл");
            a[k] = null;
        }
        else
        {
            Console.WriteLine("Заказ оплачен");
        }
    }

    public override string ToString()
    {
        StringBuilder sb = new();
        for (int i = 0; i < a.Length; i++)
        {
            sb.Append($"Место {i}: ");
            sb.AppendLine(a[i] == null ? "свободно" : a[i]!.ToString());
        }
        return sb.ToString();
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Cafe cafe = new(3);
        bool run = true;

        while (run)
        {
            Console.WriteLine("\n1 - посадить клиента\n2 - принять заказ\n3 - показать кафе\n0 - выход");
            Console.Write("Выбор: ");
            string? input = Console.ReadLine();

            if (!int.TryParse(input, out int cmd))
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
                    Console.Write("Имя: ");
                    string name = Console.ReadLine() ?? "";

                    Console.Write("Деньги: ");
                    double money = double.TryParse(Console.ReadLine(), out double m) ? m : 0;

                    Console.WriteLine(cafe.Zap(new Client(name, money)) ? "Посажен" : "Мест нет");
                    break;
                case 2:
                    Console.Write("Номер места: ");

                    if (int.TryParse(Console.ReadLine(), out int k))
                    {
                        cafe.TakeOrder(k);
                    }
                    else
                    {
                        Console.WriteLine("Некорректный ввод");
                    }
                    break;
                case 3:
                    Console.WriteLine(cafe.ToString());
                    break;
                default:
                    Console.WriteLine("Нет такого пункта");
                    break;
            }
        }

        return 0;
    }
}
