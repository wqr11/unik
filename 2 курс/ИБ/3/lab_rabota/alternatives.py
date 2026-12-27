from collections import Counter
from math import gcd

RU_ALPHA = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'

RU_POLY_ALPHA = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя .,'

VOC = [' и ', ' в ', ' не ', ' на ', ' что ', ' по ', ' к ', ' но ', ' у ', ' как ', ' это ']


# ==============================================================================
# a) МЕТОД ПЕРЕСТАНОВКИ СИМВОЛОВ (размер блока от 4 до 8 символов)
# ==============================================================================
def validate_perm_key(key):
    if not (4 <= len(key) <= 8):
        raise ValueError("Размер блока перестановки должен быть от 4 до 8 символов")
    if sorted(key) != list(range(len(key))):
        raise ValueError("Ключ должен быть перестановкой чисел от 0 до n-1")


def perm_encrypt(key, text):
    validate_perm_key(key)
    block_size = len(key)
    # Дополняем пробелами до кратности размеру блока
    while len(text) % block_size != 0:
        text += ' '

    result = ''
    for i in range(0, len(text), block_size):
        block = text[i:i + block_size]
        result += ''.join(block[k] for k in key)
    return result


def perm_decrypt(key, ciphertext):
    validate_perm_key(key)
    block_size = len(key)
    inv_key = [0] * block_size
    for i, k in enumerate(key):
        inv_key[k] = i

    result = ''
    for i in range(0, len(ciphertext), block_size):
        block = ciphertext[i:i + block_size]
        if len(block) < block_size:
            result += block
        else:
            result += ''.join(block[k] for k in inv_key)
    return result


def perm_cryptanalysis(ciphertext, block_size=4):
    from itertools import permutations
    if not (4 <= block_size <= 8):
        print("[-] Размер блока для анализа должен быть от 4 до 8")
        return None, None

    best_score = -1
    best_key = None
    best_text = ''

    # Для больших блоков (6..8) полный перебор долгий, ограничиваем первыми 20000
    max_checks = 20000 if block_size > 5 else None
    for idx, perm in enumerate(permutations(range(block_size))):
        if max_checks and idx >= max_checks:
            break
        candidate = perm_decrypt(list(perm), ciphertext)
        score = sum(candidate.lower().count(w) for w in VOC)
        if score > best_score:
            best_score = score
            best_key = list(perm)
            best_text = candidate

    return best_key, best_text


# ==============================================================================
# b) МЕТОД ГАММИРОВАНИЯ (сложение с гаммой, размер гаммы от 4 до 8 символов)
# ==============================================================================
def validate_gamma_key(gamma):
    if not (4 <= len(gamma) <= 8):
        raise ValueError("Размер гаммы должен быть от 4 до 8 символов")


def gamma_encrypt(gamma, text):
    validate_gamma_key(gamma)
    result = ''
    g_len = len(gamma)
    for i, ch in enumerate(text):
        code = ord(ch) + ord(gamma[i % g_len])
        result += chr(code)
    return result


def gamma_decrypt(gamma, ciphertext):
    validate_gamma_key(gamma)
    result = ''
    g_len = len(gamma)
    for i, ch in enumerate(ciphertext):
        code = ord(ch) - ord(gamma[i % g_len])
        result += chr(code)
    return result


def gamma_cryptanalysis(ciphertext, gamma_len=4):
    if not (4 <= gamma_len <= 8):
        print("[-] Размер гаммы должен быть от 4 до 8")
        return None, None

    gamma_chars = []
    space_code = ord(' ')
    for pos in range(gamma_len):
        column = ciphertext[pos::gamma_len]
        if not column:
            gamma_chars.append(chr(0))
            continue
        most_common_char = Counter(column).most_common(1)[0][0]
        key_code = ord(most_common_char) - space_code
        if key_code < 0:
            key_code = 0
        gamma_chars.append(chr(key_code))

    found_gamma = ''.join(gamma_chars)
    return found_gamma, gamma_decrypt(found_gamma, ciphertext)


# ==============================================================================
# c) ШИФР ВИЖЕНЕРА (ключевое слово от 4 до 8 символов)
# ==============================================================================
def validate_vigenere_key(keyword):
    if not (4 <= len(keyword) <= 8):
        raise ValueError("Длина ключевого слова должна быть от 4 до 8 символов")


def vigenere_encrypt(keyword, text, alpha=RU_ALPHA):
    validate_vigenere_key(keyword)
    keyword = keyword.lower()
    m = len(alpha)
    result = ''
    k_idx = 0
    for ch in text:
        low = ch.lower()
        if low in alpha:
            shift = alpha.index(keyword[k_idx % len(keyword)])
            enc_ch = alpha[(alpha.index(low) + shift) % m]
            result += enc_ch.upper() if ch.isupper() else enc_ch
            k_idx += 1
        else:
            result += ch
    return result


def vigenere_decrypt(keyword, ciphertext, alpha=RU_ALPHA):
    validate_vigenere_key(keyword)
    keyword = keyword.lower()
    m = len(alpha)
    result = ''
    k_idx = 0
    for ch in ciphertext:
        low = ch.lower()
        if low in alpha:
            shift = alpha.index(keyword[k_idx % len(keyword)])
            dec_ch = alpha[(alpha.index(low) - shift) % m]
            result += dec_ch.upper() if ch.isupper() else dec_ch
            k_idx += 1
        else:
            result += ch
    return result


def vigenere_cryptanalysis(ciphertext, key_len=4, alpha=RU_ALPHA):
    if not (4 <= key_len <= 8):
        print("[-] Длина ключа должна быть от 4 до 8")
        return None, None

    filtered = [ch.lower() for ch in ciphertext if ch.lower() in alpha]
    m = len(alpha)
    target_idx = alpha.index('о')  # самая частая буква русского языка
    key = ''

    for pos in range(key_len):
        column = filtered[pos::key_len]
        if not column:
            key += alpha[0]
            continue
        most_common = Counter(column).most_common(1)[0][0]
        shift = (alpha.index(most_common) - target_idx) % m
        key += alpha[shift]

    return key, vigenere_decrypt(key, ciphertext, alpha)


# ==============================================================================
# d) ШИФР ПОЛИБИЯ (квадрат 6x6 для русского алфавита + пробел, '.', ',')
# ==============================================================================
def _build_polybius_square(alpha=RU_POLY_ALPHA, size=6):
    char_to_pos = {}
    pos_to_char = {}
    for idx, ch in enumerate(alpha[:size * size]):
        r, c = divmod(idx, size)
        char_to_pos[ch] = (r + 1, c + 1)
        pos_to_char[(r + 1, c + 1)] = ch
    return char_to_pos, pos_to_char


def polybius_encrypt(text, alpha=RU_POLY_ALPHA, size=6):
    char_to_pos, _ = _build_polybius_square(alpha, size)
    codes = []
    for ch in text.lower():
        if ch in char_to_pos:
            r, c = char_to_pos[ch]
            codes.append(f"{r}{c}")
        else:
            codes.append(ch)
    return ' '.join(codes)


def polybius_decrypt(ciphertext, alpha=RU_POLY_ALPHA, size=6):
    _, pos_to_char = _build_polybius_square(alpha, size)
    result = ''
    for token in ciphertext.split(' '):
        if len(token) == 2 and token.isdigit():
            r, c = int(token[0]), int(token[1])
            result += pos_to_char.get((r, c), token)
        else:
            result += token
    return result


def polybius_cryptanalysis(ciphertext):
    tokens = [t for t in ciphertext.split(' ') if len(t) == 2 and t.isdigit()]
    counts = Counter(tokens)
    print("===== Частоты координат (Полибий) =====")
    for tok, cnt in counts.most_common(10):
        print(f"Пара {tok}: {cnt} шт.")
    print("=======================================")
    # Без ключа квадрат Полибия стандартный, поэтому сразу возвращаем расшифровку
    return polybius_decrypt(ciphertext)


# ==============================================================================
# e) МЕТОД PLAYFAIR (Плейфера, таблица 6x6)
# ==============================================================================
def _build_playfair_matrix(keyword, alpha=RU_POLY_ALPHA, size=6):
    seen = []
    for ch in (keyword.lower() + alpha):
        if ch in alpha and ch not in seen:
            seen.append(ch)
    matrix = [seen[i * size:(i + 1) * size] for i in range(size)]
    pos = {matrix[r][c]: (r, c) for r in range(size) for c in range(size)}
    return matrix, pos


def _prepare_bigrams(text, pad_char='х'):
    cleaned = [ch.lower() for ch in text if ch.lower() in RU_POLY_ALPHA]
    bigrams = []
    i = 0
    while i < len(cleaned):
        a = cleaned[i]
        if i + 1 < len(cleaned):
            b = cleaned[i + 1]
            if a == b:
                bigrams.append((a, pad_char))
                i += 1
            else:
                bigrams.append((a, b))
                i += 2
        else:
            bigrams.append((a, pad_char))
            i += 1
    return bigrams


def playfair_encrypt(keyword, text, size=6):
    matrix, pos = _build_playfair_matrix(keyword, RU_POLY_ALPHA, size)
    bigrams = _prepare_bigrams(text)
    result = ''
    for a, b in bigrams:
        ra, ca = pos[a]
        rb, cb = pos[b]
        if ra == rb:
            result += matrix[ra][(ca + 1) % size] + matrix[rb][(cb + 1) % size]
        elif ca == cb:
            result += matrix[(ra + 1) % size][ca] + matrix[(rb + 1) % size][cb]
        else:
            result += matrix[ra][cb] + matrix[rb][ca]
    return result


def playfair_decrypt(keyword, ciphertext, size=6):
    matrix, pos = _build_playfair_matrix(keyword, RU_POLY_ALPHA, size)
    cleaned = [ch.lower() for ch in ciphertext if ch.lower() in RU_POLY_ALPHA]
    result = ''
    for i in range(0, len(cleaned) - 1, 2):
        a, b = cleaned[i], cleaned[i + 1]
        ra, ca = pos[a]
        rb, cb = pos[b]
        if ra == rb:
            result += matrix[ra][(ca - 1) % size] + matrix[rb][(cb - 1) % size]
        elif ca == cb:
            result += matrix[(ra - 1) % size][ca] + matrix[(rb - 1) % size][cb]
        else:
            result += matrix[ra][cb] + matrix[rb][ca]
    return result


def playfair_cryptanalysis(ciphertext):
    cleaned = ''.join(ch.lower() for ch in ciphertext if ch.lower() in RU_POLY_ALPHA)
    bigrams = [cleaned[i:i + 2] for i in range(0, len(cleaned) - 1, 2)]
    counts = Counter(bigrams)
    print("===== Топ биграмм (Playfair) =====")
    for bg, cnt in counts.most_common(10):
        print(f"Биграмма '{bg}': {cnt} шт.")
    print("==================================")
    return counts.most_common(10)


# ==============================================================================
# f) АФФИННЫЙ ШИФР: E(x) = (a * x + b) mod m
# ==============================================================================
def _mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


def affine_encrypt(a, b, text, alpha=RU_ALPHA):
    m = len(alpha)
    if gcd(a, m) != 1:
        raise ValueError(f"Ключ 'a' ({a}) должен быть взаимно прост с {m}")
    result = ''
    for ch in text:
        low = ch.lower()
        if low in alpha:
            x = alpha.index(low)
            enc = alpha[(a * x + b) % m]
            result += enc.upper() if ch.isupper() else enc
        else:
            result += ch
    return result


def affine_decrypt(a, b, ciphertext, alpha=RU_ALPHA):
    m = len(alpha)
    a_inv = _mod_inverse(a, m)
    if a_inv is None:
        raise ValueError(f"Обратный элемент для a={a} по модулю {m} не найден")
    result = ''
    for ch in ciphertext:
        low = ch.lower()
        if low in alpha:
            y = alpha.index(low)
            dec = alpha[(a_inv * (y - b)) % m]
            result += dec.upper() if ch.isupper() else dec
        else:
            result += ch
    return result


def affine_cryptanalysis(ciphertext, alpha=RU_ALPHA):
    m = len(alpha)
    best_score = -1
    best_key = None
    best_text = ''

    for a in range(1, m):
        if gcd(a, m) != 1:
            continue
        for b in range(m):
            candidate = affine_decrypt(a, b, ciphertext, alpha)
            score = sum(candidate.lower().count(w) for w in VOC)
            if score > best_score:
                best_score = score
                best_key = (a, b)
                best_text = candidate

    return best_key, best_text
