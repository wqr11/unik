from string import ascii_lowercase, digits
from random import randint

ALPHA = ascii_lowercase + digits
ALPHA_LEN = len(ALPHA)
LENGTH = 7

def generate() -> str:
    password = ""
    for i in range(LENGTH):
        password += ALPHA[randint(0, ALPHA_LEN-1)]
    return password

def compute_time():
    V_min = 15
    max_t_year = (ALPHA_LEN**LENGTH) / V_min / 60 / 24 / 365
    avg_t_year = max_t_year / 2

    print("===== Оценка надежности =====")
    print(f"Максимальное время полного перебора (лет): {max_t_year}")
    print(f"Среднее время подбора, {avg_t_year}")

print(generate())
compute_time()