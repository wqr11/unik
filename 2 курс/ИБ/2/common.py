"""Общие функции: ввод/вывод, статистика, сведения о программе, лицензия."""
import datetime, hashlib, json, os
from collections import Counter

AUTHOR = "Фамилия И.О., группа XXX"      # замените на свои данные
DEV_DATE = "24.12.2026"
LIC_FILE = "license.json"
LIC_DAYS = 30
# в программе хранится не сам ключ, а его SHA-256
LIC_HASH = hashlib.sha256(b"KGEU-LAB3-2026").hexdigest()

def check_license():
    """Запрашивает ключ при первом запуске и отсчитывает срок лицензии."""
    today = datetime.date.today()
    if os.path.exists(LIC_FILE):
        with open(LIC_FILE, encoding="utf-8") as f:
            start = datetime.date.fromisoformat(json.load(f)["start"])
    else:
        key = input("Введите лицензионный ключ: ").strip()
        if hashlib.sha256(key.encode()).hexdigest() != LIC_HASH:
            raise SystemExit("[-] Неверный ключ")
        start = today
        with open(LIC_FILE, "w", encoding="utf-8") as f:
            json.dump({"start": start.isoformat()}, f)
    left = LIC_DAYS - (today - start).days
    if not 0 < left <= LIC_DAYS:
        raise SystemExit("[-] Срок действия лицензии истёк")
    print(f"[+] Лицензия активна, осталось дней: {left}")

def about(method):
    print(f"\nМетод: {method}\nАвтор: {AUTHOR}\nДата разработки: {DEV_DATE}\n")

def reading():
    """Читает текст из консоли или файла (UTF-8 или Windows-1251)."""
    source = input("Источник: 'к' - консоль, 'ф' - файл: ").strip()
    if source == "к":
        return input("Введите текст: ")
    if source == "ф":
        name = input("Имя файла: ").strip()
        try:
            with open(name, encoding="utf-8-sig", newline="") as f:
                return f.read().rstrip("\n")
        except UnicodeDecodeError:
            with open(name, encoding="cp1251", newline="") as f:
                return f.read().rstrip("\n")
    raise SystemExit("[-] Неверный источник")

def writing(data):
    """Выводит результат на экран или записывает в файл."""
    target = input("Вывод: 'к' - консоль, 'ф' - файл: ").strip()
    if target == "ф":
        name = input("Имя файла: ").strip()
        with open(name, "w", encoding="utf-8", newline="") as f:
            f.write(data)
        print("[+] Записано в", name)
    else:
        print("Результат:", data)

def stats(title, text, top=10):
    """Частоты самых распространённых символов."""
    print(f"\n{title}: всего символов {len(text)}")
    for ch, n in Counter(text).most_common(top):
        print(f"  {ch!r:6} {n:5}  {n / len(text):6.1%}")