using System;

delegate void BuyerEventHandler(int amount);

class Shop
{
    public static int GoodsCount;

    public void OnEvent1(int amount)
    {
        Console.WriteLine($"Товар в магазине: {GoodsCount}");
    }

    public void OnEvent2(int amount)
    {
        Console.WriteLine("Заказать товар на базе");
    }
}

class Buyer
{
    private int needCount;
    private bool isEvent2Raised = false;

    public event BuyerEventHandler? Event1;
    public event BuyerEventHandler? Event2;

    public bool IsEvent2Raised
    {
        get { return isEvent2Raised; }
    }

    public Buyer(int needCount)
    {
        this.needCount = needCount;
    }

    public void Buy()
    {
        if (needCount <= Shop.GoodsCount)
        {
            Shop.GoodsCount -= needCount;
            Event1?.Invoke(needCount);
        }
        else
        {
            isEvent2Raised = true;
            Event2?.Invoke(needCount);
        }
    }

    public void OnEvent1(int amount)
    {
        Console.WriteLine($"Купил товар: {amount}");
    }

    public void OnEvent2(int amount)
    {
        Console.WriteLine($"Не смог купить товар: {amount}");
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Random rand = new();
        Shop shop = new();
        Shop.GoodsCount = rand.Next(20, 80);

        Console.WriteLine($"Начальный товар в магазине: {Shop.GoodsCount}");

        while (true)
        {
            int want = rand.Next(1, 25);
            Buyer buyer = new(want);

            buyer.Event1 += buyer.OnEvent1;
            buyer.Event1 += shop.OnEvent1;
            buyer.Event2 += buyer.OnEvent2;
            buyer.Event2 += shop.OnEvent2;

            buyer.Buy();

            buyer.Event1 -= buyer.OnEvent1;
            buyer.Event1 -= shop.OnEvent1;
            buyer.Event2 -= buyer.OnEvent2;
            buyer.Event2 -= shop.OnEvent2;

            if (buyer.IsEvent2Raised)
            {
                break;
            }
        }

        return 0;
    }
}
