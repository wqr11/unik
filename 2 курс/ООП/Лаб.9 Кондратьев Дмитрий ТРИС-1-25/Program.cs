using System;
using System.Collections.Generic;
using System.Linq;

class Room
{
    private int id;
    private string number;
    private string category;
    private int capacity;
    private double pricePerNight;
    private DateTime lastRenovation;

    public int Id { get { return id; } set { id = value; } }
    public string Number { get { return number; } set { number = value; } }
    public string Category { get { return category; } set { category = value; } }
    public int Capacity { get { return capacity; } set { capacity = value; } }
    public double PricePerNight { get { return pricePerNight; } set { pricePerNight = value; } }
    public DateTime LastRenovation { get { return lastRenovation; } set { lastRenovation = value; } }

    public Room(
        int id,
        string number,
        string category,
        int capacity,
        double pricePerNight,
        DateTime lastRenovation)
    {
        this.id = id;
        this.number = number;
        this.category = category;
        this.capacity = capacity;
        this.pricePerNight = pricePerNight;
        this.lastRenovation = lastRenovation;
    }
}

class Booking
{
    private int id;
    private int roomId;
    private string guest;
    private DateTime checkIn;
    private int nights;

    public int Id { get { return id; } set { id = value; } }
    public int RoomId { get { return roomId; } set { roomId = value; } }
    public string Guest { get { return guest; } set { guest = value; } }
    public DateTime CheckIn { get { return checkIn; } set { checkIn = value; } }
    public int Nights { get { return nights; } set { nights = value; } }

    public Booking(int id, int roomId, string guest, DateTime checkIn, int nights)
    {
        this.id = id;
        this.roomId = roomId;
        this.guest = guest;
        this.checkIn = checkIn;
        this.nights = nights;
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Random rand = new(13);

        string[] roomNumbers = { "101", "102", "103", "201", "202", "301", "302" };
        string[] categories = { "Standard", "Deluxe", "Suite" };
        string[] guests = { "Кондратьев Д.О.", "Григорьев Д.В.", "Ахметшин Ф.Р.", "Кузнецов М.Д.", "Стрелецкий В.Н." };

        // Коллекция A
        List<Room> rooms = Enumerable.Range(0, 7)
            .Select(i => new Room(
                i + 1,
                roomNumbers[i],
                categories[i % categories.Length],
                rand.Next(1, 5),
                rand.Next(25, 121) * 100,
                new DateTime(2026, 1, 1).AddDays(rand.Next(0, 1400))
            ))
            .ToList();

        // Коллекция B
        List<Booking> bookings = Enumerable.Range(0, 7)
            .Select(i => new Booking(
                i + 1,
                rooms[i % rooms.Count].Id,
                guests[i % guests.Length],
                new DateTime(2026, 5, 1).AddDays(rand.Next(0, 40)),
                rand.Next(1, 6)
            ))
            .ToList();

        // Добавляем пару повторных броней для проверки постоянных гостей
        bookings.Add(new Booking(8, rooms[0].Id, guests[0], new DateTime(2026, 7, 10), rand.Next(2, 5)));
        bookings.Add(new Booking(9, rooms[1].Id, guests[1], new DateTime(2026, 8, 5), rand.Next(1, 4)));

        // Проверка сгенерированных данных
        Console.WriteLine("===== Исходные номера (коллекция А) =====");
        Console.WriteLine($"{"ID",-4} {"№",-6} {"Класс",-10} {"Мест",5} {"Цена",10} {"Ремонт",12}");

        foreach (Room r in rooms)
        {
            Console.WriteLine($"{r.Id,-4} {r.Number,-6} {r.Category,-10} {r.Capacity,5} {r.PricePerNight,10:F2} {r.LastRenovation,12:yyyy-MM-dd}");
        }

        Console.WriteLine();

        Console.WriteLine("===== Исходные брони (коллекция В) =====");
        Console.WriteLine($"{"ID",-4} {"RoomId",6} {"Гость",-16} {"Заезд",12} {"Ночей",10}");

        foreach (Booking b in bookings)
        {
            Console.WriteLine($"{b.Id,-4} {b.RoomId,6} {b.Guest,-16} {b.CheckIn,12:yyyy-MM-dd} {b.Nights,10}");
        }

        Console.WriteLine();

        Console.Write("Введите N (количество пропущенных записей): ");
        int n = int.TryParse(Console.ReadLine(), out int val) && val >= 0 ? val : 0;

        DateTime periodStart = new(2026, 5, 1);
        DateTime periodEnd = new(2026, 5, 15);

        // (Задание 1 - постраничная выборка)
        var q1Query = (from r in rooms orderby r.LastRenovation select r).Skip(n).Take(5).ToList();

        var q1Method = rooms.OrderBy(r => r.LastRenovation).Skip(n).Take(5).ToList();

        PrintRoomsPage("(Задание 1) Страница номеров [query]", q1Query);
        PrintRoomsPage("(Задание 1) Страница номеров [method]", q1Method);

        // (Задание 2а - свободные в период номера)
        var q2FreeQuery = (from r in rooms
                           where !(from b in bookings
                                   where b.CheckIn < periodEnd && b.CheckIn.AddDays(b.Nights) > periodStart
                                   select b.RoomId).Contains(r.Id)
                           select r).ToList();

        var q2FreeMethod = rooms
            .Where(r => !bookings.Any(b =>
                b.RoomId == r.Id &&
                b.CheckIn < periodEnd &&
                b.CheckIn.AddDays(b.Nights) > periodStart))
            .ToList();

        PrintFreeRooms("(Задание 2а) Свободные номера [query]", q2FreeQuery);
        PrintFreeRooms("(Задание 2а) Свободные номера [method]", q2FreeMethod);

        // (Задание 2б - средняя выручка по классам номеров)
        var q2AvgQuery = (from r in rooms
                          join b in bookings on r.Id equals b.RoomId into rb
                          group new { r, rb } by r.Category into g
                          select new
                          {
                              Category = g.Key,
                              AvgRevenue = g.SelectMany(x => x.rb).Any()
                                  ? g.SelectMany(x => x.rb)
                                      .Average(b => b.Nights * rooms.First(room => room.Id == b.RoomId).PricePerNight)
                                  : 0.0,
                          }).ToList();

        var q2AvgMethod = rooms.GroupJoin(
                bookings,
                r => r.Id,
                b => b.RoomId,
                (r, rb) => new { r.Category, Revenues = rb.Select(b => b.Nights * r.PricePerNight) }
            )
            .GroupBy(x => x.Category)
            .Select(g =>
            {
                var allRevs = g.SelectMany(x => x.Revenues).ToList();
                return new
                {
                    Category = g.Key,
                    AvgRevenue = allRevs.Any() ? allRevs.Average() : 0.0,
                };
            })
            .ToList();

        Console.WriteLine();
        Console.WriteLine("===== Задание 2б. Средняя выручка по классам [query] =====");
        Console.WriteLine($"{"Класс",-12} {"Средняя выручка",16}");

        foreach (var item in q2AvgQuery)
        {
            Console.WriteLine($"{item.Category,-12} {item.AvgRevenue,16:F2}");
        }

        Console.WriteLine();
        Console.WriteLine("===== Задание 2б. Средняя выручка по классам [method] =====");
        Console.WriteLine($"{"Класс",-12} {"Средняя выручка",16}");

        foreach (var item in q2AvgMethod)
        {
            Console.WriteLine($"{item.Category,-12} {item.AvgRevenue,16:F2}");
        }

        // (Задание 3а - постоянные гости с суммой прожитий)
        var q3GuestsQuery = (from b in bookings
                             join r in rooms on b.RoomId equals r.Id
                             group new { b, r } by b.Guest into g
                             where g.Count() > 1
                             select new
                             {
                                 Guest = g.Key,
                                 BookingsCount = g.Count(),
                                 TotalNights = g.Sum(x => x.b.Nights),
                                 TotalSpent = g.Sum(x => x.b.Nights * x.r.PricePerNight)
                             }).ToList();

        var q3GuestsMethod = bookings
            .Join(rooms, b => b.RoomId, r => r.Id, (b, r) => new { b, r })
            .GroupBy(x => x.b.Guest)
            .Where(g => g.Count() > 1)
            .Select(g => new
            {
                Guest = g.Key,
                BookingsCount = g.Count(),
                TotalNights = g.Sum(x => x.b.Nights),
                TotalSpent = g.Sum(x => x.b.Nights * x.r.PricePerNight)
            })
            .ToList();

        Console.WriteLine();
        Console.WriteLine("===== Задание 3а. Постоянные гости [query] =====");
        Console.WriteLine($"{"Гость",-16} {"Броней",7} {"Ночей",7} {"Сумма",14}");
        foreach (var g in q3GuestsQuery)
        {
            Console.WriteLine($"{g.Guest,-16} {g.BookingsCount,7} {g.TotalNights,7} {g.TotalSpent,14:F2}");
        }

        Console.WriteLine();
        Console.WriteLine("===== Задание 3а. Постоянные гости [method] =====");
        Console.WriteLine($"{"Гость",-16} {"Броней",7} {"Ночей",7} {"Сумма",14}");
        foreach (var g in q3GuestsMethod)
        {
            Console.WriteLine($"{g.Guest,-16} {g.BookingsCount,7} {g.TotalNights,7} {g.TotalSpent,14:F2}");
        }

        // (Задание 3б - самый доходный класс номеров)
        var q3TopClassQuery = (from r in rooms
                               join b in bookings on r.Id equals b.RoomId
                               group b.Nights * r.PricePerNight by r.Category into g
                               orderby g.Sum() descending
                               select new { Category = g.Key, TotalRevenue = g.Sum() }).FirstOrDefault();

        var q3TopClassMethod = rooms
            .Join(bookings, r => r.Id, b => b.RoomId, (r, b) => new { r.Category, Revenue = b.Nights * r.PricePerNight })
            .GroupBy(x => x.Category)
            .Select(g => new { Category = g.Key, TotalRevenue = g.Sum(x => x.Revenue) })
            .OrderByDescending(x => x.TotalRevenue)
            .FirstOrDefault();

        Console.WriteLine();
        Console.WriteLine("===== Задание 3б. Самый доходный класс [query] =====");

        if (q3TopClassQuery != null)
        {
            Console.WriteLine($"{q3TopClassQuery.Category,-12} {q3TopClassQuery.TotalRevenue,14:F2}");
        }

        Console.WriteLine();
        Console.WriteLine("===== Задание 3б. Самый доходный класс [method] =====");

        if (q3TopClassMethod != null)
        {
            Console.WriteLine($"{q3TopClassMethod.Category,-12} {q3TopClassMethod.TotalRevenue,14:F2}");
        }

        return 0;
    }

    private static void PrintRoomsPage(string title, List<Room> list)
    {
        Console.WriteLine();
        Console.WriteLine($"===== {title} =====");
        Console.WriteLine($"{"№",-6} {"Класс",-10} {"Мест",5} {"Цена",10} {"Ремонт",12}");
        foreach (Room r in list)
        {
            Console.WriteLine($"{r.Number,-6} {r.Category,-10} {r.Capacity,5} {r.PricePerNight,10:F2} {r.LastRenovation:yyyy-MM-dd}");
        }
    }

    private static void PrintFreeRooms(string title, List<Room> list)
    {
        Console.WriteLine();
        Console.WriteLine($"===== {title} =====");
        Console.WriteLine($"{"№",-6} {"Класс",-10} {"Цена",10}");
        foreach (Room r in list)
        {
            Console.WriteLine($"{r.Number,-6} {r.Category,-10} {r.PricePerNight,10:F2}");
        }
    }
}
