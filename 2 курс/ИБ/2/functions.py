"""Шифр Цезаря, вариант 1: заданный алфавит."""
def encryption(key, text, alpha):
    result = ""
    for p in text:
        if p in alpha:
            result += alpha[(alpha.index(p) + key) % len(alpha)]
        else:
            # не меняем символы вне алфавита
            result += p
    return result

def decryption(key, text, alpha):
    return encryption(-key, text, alpha)