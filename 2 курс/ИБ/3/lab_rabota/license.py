import os
from json import JSONDecoder, JSONEncoder
from datetime import timedelta, datetime
from time import time

VALID_CERT_KEY = "this-is-my-key"
LICENSE_FILE = "license"
LICENSE_DAYS = 30

def check_license() -> bool:
    if not os.path.exists(LICENSE_FILE):
        return activate()

    with open(LICENSE_FILE, "r", encoding="utf-8") as f:
        read = f.read().strip()
        if len(read) <= 0:
            return activate()

        doc = JSONDecoder().decode(read)
        expires_at = doc["expires_at"]

        if time() > expires_at:
            print("===== Лицензия ИСТЕКЛА =====")
            return activate()

        days_left = int((expires_at - time()) / 86400)
        print(f"[+] Лицензия активна. Осталось дней: {days_left}")
        return True


def activate() -> bool:
    password = input("Введите ключ активации: ").strip()
    if password == VALID_CERT_KEY:
        expires_at = (datetime.now() + timedelta(days=LICENSE_DAYS)).timestamp()
        data = JSONEncoder().encode({"expires_at": expires_at})

        with open(LICENSE_FILE, "w", encoding="utf-8") as f:
            f.write(data)

        print(f"[+] Программа активирована на {LICENSE_DAYS} дней!")
        return True
    else:
        print("Неверный ключ")
        return False
