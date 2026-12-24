"""Перестановка, гаммирование, Виженер, Полибий, Плейфер, аффинный шифр."""
import re

# 33 буквы в нижнем регистре
ABC = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
PAD = "_"

def shift_letters(text, func):
    """Применяет func(номер буквы, порядковый номер) к русским буквам."""
    res, n = [], 0
    for ch in text:
        low = ch.lower()
        if low in ABC:
            new = ABC[func(ABC.index(low), n) % len(ABC)]
            res.append(new.upper() if ch.isupper() else new)
            n += 1
        else:
            res.append(ch)
    return "".join(res)

# перестановка
def parse_perm(key):
    order = [int(c) - 1 for c in key]
    if not 4 <= len(order) <= 8 or sorted(order) != list(range(len(order))):
        raise ValueError("ключ - перестановка цифр 1..n, n от 4 до 8, например 3142")
    return order

def perm(text, key, decrypt=False):
    order = parse_perm(key)
    n = len(order)
    if not decrypt:
        # дополняем последний блок
        text += PAD * (-len(text) % n)
    elif len(text) % n:
        raise ValueError("длина шифротекста не кратна длине блока")
    res = []
    for i in range(0, len(text), n):
        block = text[i:i + n]
        if decrypt:
            out = [""] * n
            for pos, src in enumerate(order):
                out[src] = block[pos]
        else:
            out = [block[src] for src in order]
        res.append("".join(out))
    res = "".join(res)
    return res.rstrip(PAD) if decrypt else res

# гаммирование
def gamma(text, key, decrypt=False):
    g = key.encode("cp1251")
    if not 4 <= len(g) <= 8:
        raise ValueError("длина гаммы от 4 до 8 символов")
    data = bytes.fromhex(text) if decrypt else text.encode("cp1251")
    out = bytes(b ^ g[i % len(g)] for i, b in enumerate(data))
    return out.decode("cp1251") if decrypt else out.hex()

# Виженер
def vigenere(text, key, decrypt=False):
    key = key.lower()
    if not 4 <= len(key) <= 8 or any(c not in ABC for c in key):
        raise ValueError("ключ - русское слово из 4-8 букв")
    k = [ABC.index(c) for c in key]
    sign = -1 if decrypt else 1
    return shift_letters(text, lambda x, n: x + sign * k[n % len(k)])

# аффинный
def affine(text, key, decrypt=False):
    a, b = map(int, key.split())
    if a % 3 == 0 or a % 11 == 0:
        raise ValueError("a должно быть взаимно простым с 33")
    if decrypt:
        inv = pow(a, 19, 33) # a^(φ(33)-1) mod 33
        return shift_letters(text, lambda y, n: inv * (y - b))
    return shift_letters(text, lambda x, n: a * x + b)

# квадраты Полибия и Плейфера
def square(key, alphabet):
    """Сначала буквы ключевого слова без повторов, затем остальные."""
    return "".join(dict.fromkeys(c for c in key.lower() + alphabet if c in alphabet))

def polybius(text, key, decrypt=False):
    sq = square(key, ABC + " .,") # 36 знаков, квадрат 6x6
    if decrypt:
        def repl(m):
            if m[1]:
                return m[1] # цифра исходного текста
            return sq[(int(m[2]) - 1) * 6 + int(m[3]) - 1]
        return re.sub(r"#(\d)|([1-6])([1-6])", repl, text)
    res = []
    for ch in text.lower():
        if ch in sq:
            row, col = divmod(sq.index(ch), 6)
            res.append(f"{row + 1}{col + 1}")
        else:
            res.append("#" + ch if ch.isdigit() else ch)
    return "".join(res)

def playfair(text, key, decrypt=False):
    abc = ABC.replace("ё", "")               # 32 буквы, таблица 4x8
    sq = square(key.replace("ё", "е"), abc)
    s = [c for c in text.lower().replace("ё", "е") if c in abc]
    if decrypt:
        if len(s) % 2:
            raise ValueError("в шифротексте нечётное число букв")
        pairs = [s[i:i + 2] for i in range(0, len(s), 2)]
    else:
        pairs, i = [], 0
        while i < len(s):
            a = s[i]
            filler = "х" if a != "х" else "ъ"
            if i + 1 < len(s) and s[i + 1] != a:
                pairs.append([a, s[i + 1]])
                i += 2
            else: # двойная буква или конец текста
                pairs.append([a, filler])
                i += 1
    step, res = (-1 if decrypt else 1), ""
    for a, b in pairs:
        r1, c1 = divmod(sq.index(a), 8)
        r2, c2 = divmod(sq.index(b), 8)
        if r1 == r2: # одна строка
            c1, c2 = (c1 + step) % 8, (c2 + step) % 8
        elif c1 == c2: # один столбец
            r1, r2 = (r1 + step) % 4, (r2 + step) % 4
        else: # прямоугольник
            c1, c2 = c2, c1
        res += sq[r1 * 8 + c1] + sq[r2 * 8 + c2]
    return res