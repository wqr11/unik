import string
import msvcrt
import sys

ALPHA = string.ascii_lowercase  # английский алфавит: a-z (индексы 0..25)


def shift_alpha(ch: str, delta: int) -> str:
    idx = ALPHA.index(ch.lower())
    return ALPHA[(idx + delta) % 26]


def letter_by_pos(pos: int) -> str:
    # Позиция в алфавите от 1 до 26; если больше 26 — берём остаток от деления на 26
    if pos > 26:
        pos = pos % 26
    idx = 25 if pos == 0 else pos - 1
    return ALPHA[idx]


def build_password_v1(w1: str, w2: str, w3: str) -> str:
    # (1) Сумма длин 1-го и 3-го слов -> буква на этой позиции
    c1 = letter_by_pos(len(w1) + len(w3))

    # (2) Буква, предшествующая последнему символу 2-го слова (если a -> z)
    last_w2 = w2[-1].lower()
    c2 = "z" if last_w2 == "a" else shift_alpha(last_w2, -1)

    # (3) Если длина 3-го слова нечётная -> следующая за средним символом (если z -> a),
    #    если чётная -> предшествующая первому из двух средних (если a -> z)
    n3 = len(w3)
    if n3 % 2 == 1:
        mid = w3[n3 // 2].lower()
        c3 = "a" if mid == "z" else shift_alpha(mid, 1)
    else:
        mid1 = w3[n3 // 2 - 1].lower()
        c3 = "z" if mid1 == "a" else shift_alpha(mid1, -1)

    # (4) Буква, следующая за первым символом 1-го слова (если z -> a)
    first_w1 = w1[0].lower()
    c4 = "a" if first_w1 == "z" else shift_alpha(first_w1, 1)

    return c1 + c2 + c3 + c4


def input_masked(prompt: str = "Введите пароль: ") -> str:
    sys.stdout.write(prompt)
    sys.stdout.flush()

    chars = []
    while True:
        ch = msvcrt.getwch()
        if ch in ("\r", "\n"):
            print()
            break
        elif ch == "\b":
            if chars:
                chars.pop()
                sys.stdout.write("\b \b")
                sys.stdout.flush()
        else:
            chars.append(ch)
            sys.stdout.write("*")
            sys.stdout.flush()
    return "".join(chars)


if __name__ == "__main__":
    word1, word2, word3 = "Sony", "Hewlett", "Packard"
    print(f"Исходные слова: {word1}, {word2}, {word3}")

    result_password = build_password_v1(word1, word2, word3)
    print(f"Вычисленный пароль: {result_password}")

    user_password = input_masked("Введите пароль для аутентификации: ")

    if user_password == result_password:
        print("Результат аутентификации: пароль верен.")
    else:
        print("Результат аутентификации: пароль неверен.")