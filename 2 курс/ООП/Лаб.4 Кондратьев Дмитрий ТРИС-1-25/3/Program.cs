using System;

class Man
{
    private string name;
    private int birthYear;

    public string Name
    {
        get { return name; }
        set { name = value; }
    }

    public int BirthYear
    {
        get { return birthYear; }
        set { birthYear = value; }
    }

    public Man(Random rand)
    {
        string[] names = { "Алексей", "Мария", "Дмитрий", "Елена", "Игорь", "Ольга" };
        name = names[rand.Next(names.Length)];
        birthYear = rand.Next(1998, 2010);
    }

    public int Age()
    {
        return DateTime.Now.Year - birthYear;
    }

    public virtual void Print()
    {
        Console.WriteLine($"Человек: имя={name}, год рождения={birthYear}, возраст={Age()}");
    }
}

class Entrant : Man
{
    private int examScore;
    private bool admitted;

    public int ExamScore
    {
        get { return examScore; }
        set { examScore = value; }
    }

    public bool Admitted
    {
        get { return admitted; }
        set { admitted = value; }
    }

    public Entrant(Random rand) : base(rand)
    {
        examScore = rand.Next(120, 301);
        admitted = false;
    }

    public void Acted(int passingScore)
    {
        admitted = examScore >= passingScore;
    }

    public override void Print()
    {
        string status = admitted ? "поступил" : "не поступил";
        Console.WriteLine($"Абитуриент: имя={Name}, год={BirthYear}, возраст={Age()}, баллы={examScore}, статус={status}");
    }
}

class Student : Man
{
    private string faculty;
    private int course;
    private double avgMark;
    private double scholarship;

    public string Faculty
    {
        get { return faculty; }
        set { faculty = value; }
    }

    public int Course
    {
        get { return course; }
        set { course = value; }
    }

    public double AvgMark
    {
        get { return avgMark; }
        set { avgMark = value; }
    }

    public double Scholarship
    {
        get { return scholarship; }
        set { scholarship = value; }
    }

    public Student(Random rand) : base(rand)
    {
        string[] faculties = { "ИТ", "Экономика", "Физика", "Математика" };
        faculty = faculties[rand.Next(faculties.Length)];
        course = rand.Next(1, 5);
        avgMark = Math.Round(3.0 + rand.NextDouble() * 2.0, 2);
        scholarship = 0;
    }

    public void Grant(double minMark)
    {
        if (avgMark >= minMark)
        {
            scholarship = 2500;
        }
        else
        {
            scholarship = 0;
        }
    }

    public override void Print()
    {
        Console.WriteLine($"Студент: имя={Name}, год={BirthYear}, возраст={Age()}, ф-т={faculty}, курс={course}, ср.балл={avgMark:F2}, стипендия={scholarship:F2}");
    }
}

class Program
{
    public static int Main(string[] args)
    {
        Random rand = new(13);
        Man person;

        for (int i = 0; i < 5; i++)
        {
            if (i < 2)
            {
                person = new Man(rand);
                person.Print();
                Console.WriteLine($"    Возраст: {person.Age()}");
            }
            else
            {
                if (i % 2 == 0)
                {
                    Entrant entrant = new(rand);
                    entrant.Acted(210);
                    person = entrant;
                    person.Print();
                    Console.WriteLine($"    Возраст: {person.Age()}, поступил: {entrant.Admitted}");
                }
                else
                {
                    Student student = new(rand);
                    student.Grant(4.2);
                    person = student;
                    person.Print();
                    Console.WriteLine($"    Возраст: {person.Age()}, стипендия: {student.Scholarship:F2}");
                }
            }
            Console.WriteLine("=====");
        }

        return 0;
    }
}
