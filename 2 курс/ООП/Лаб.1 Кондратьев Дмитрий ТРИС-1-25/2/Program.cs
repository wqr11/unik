using System;
using System.Collections.Generic;

enum Day
{
    MON,
    TUE,
    WED,
    THU,
    FRI,
    SAT,
    SUN
}

enum AircraftType
{
    NONE,
    CIVIL,
    BUSINESS,
    CARGO,
    SPECIAL // частная авиация (сельхоз., пожарники и т.д)
}

class Aeroflot
{
    private string destination = "";
    private string flightNumber = "";
    private AircraftType aircraftType = AircraftType.NONE;
    private TimeOnly? departureTime = null;
    private List<Day> days = [];

    public Aeroflot(
        string destination,
        string flightNumber,
        AircraftType aircraftType,
        TimeOnly departureTime,
        List<Day> days
    )
    {
        Destination = destination;
        FlightNumber = flightNumber;
        AircraftType = aircraftType;
        DepartureTime = departureTime;
        Days = days;
    }

    public string Destination
    {
        get => this.destination;
        set => destination = string.IsNullOrWhiteSpace(value) ? "Unknown" : value;
    }

    public string FlightNumber
    {
        get => this.flightNumber;
        set => this.flightNumber = string.IsNullOrWhiteSpace(value) ? "N/A" : value;
    }

    public AircraftType AircraftType
    {
        get => this.aircraftType;
        set
        {
            if (value >= AircraftType.CIVIL && value <= AircraftType.SPECIAL)
            {
                this.aircraftType = value;
            }
        }
    }

    public TimeOnly? DepartureTime
    {
        get => this.departureTime;
        set
        {
            if (value != null)
            {
                this.departureTime = value;
            }
        }
    }

    public List<Day> Days
    {
        get => this.days;
        set
        {
            if (value.Count > 0)
            {
                this.days = value;
            }
        }
    }

    public void Print()
    {

        string daysStr = string.Join(", ", Days.Select(x =>
        {
            switch (x)
            {
                case Day.MON:
                    return "Понедельник";
                case Day.TUE:
                    return "Вторник";
                case Day.WED:
                    return "Среда";
                case Day.THU:
                    return "Четверг";
                case Day.FRI:
                    return "Пятница";
                case Day.SAT:
                    return "Суббота";
                case Day.SUN:
                    return "Воскресенье";
                default:
                    return "Неизв.";
            }
        }));

        Console.WriteLine($"Destination = {this.Destination}");
        Console.WriteLine($"FlightNumber = {this.FlightNumber}");
        Console.WriteLine($"AircraftType = {this.AircraftType}");
        Console.WriteLine($"DepartureTime = {this.DepartureTime}");
        Console.WriteLine($"Days = {daysStr}");
        Console.WriteLine("==========");

    }

}

class Program
{
    public static int Main(string[] args)
    {
        Aeroflot[] flights = new Aeroflot[]
        {
            new Aeroflot("Москва", "SU-100", AircraftType.CIVIL, new TimeOnly(8, 30),
                new List<Day> { Day.MON, Day.WED, Day.FRI }),

            new Aeroflot("Санкт-Петербург", "SU-200", AircraftType.BUSINESS, new TimeOnly(14, 15),
                new List<Day> { Day.TUE, Day.THU }),

            new Aeroflot("Москва", "SU-300", AircraftType.CARGO, new TimeOnly(22, 00),
                new List<Day> { Day.SAT, Day.SUN }),

            new Aeroflot("Казань", "SU-400", AircraftType.SPECIAL, new TimeOnly(6, 45),
                new List<Day> { Day.MON, Day.TUE, Day.WED, Day.THU, Day.FRI }),

            new Aeroflot("Новосибирск", "SU-500", AircraftType.CIVIL, new TimeOnly(11, 20),
                new List<Day> { Day.WED, Day.SAT })
        };

        Console.WriteLine("(1) Рейсы в Москву");
        foreach (var f in flights.Where(x => x.Destination == "Москва"))
        {
            f.Print();
        }

        Console.WriteLine("(2) Рейсы в пятницу");
        foreach (var f in flights.Where(x => x.Days.Contains(Day.FRI)))
        {
            f.Print();
        }

        Console.WriteLine("(3) Список рейсов в пятницу позже 7:00");
        foreach (var f in flights.Where(x => x.Days.Contains(Day.FRI) && x.DepartureTime > new TimeOnly(7, 0)))
        {
            f.Print();
        }

        return 0;
    }
}
