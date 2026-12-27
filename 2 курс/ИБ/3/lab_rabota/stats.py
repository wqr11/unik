from collections import Counter

def program_info(method="Шифр Цезаря"):
    print("=" * 55)
    print(f"Метод шифрования: {method}")
    print(f"Автор: ст. гр. ТРИС-1-25 Кондратьев Д.О.")
    print("Дата разработки: 26.12.2026г")
    print("=" * 55)

def stats(text, title):
    if not text:
        return

    total = len(text)
    counts = Counter(text)

    print(f"===== Статистика по тексту ({title}) =====")
    for char, count in counts.items():
        freq = count / total * 100
        if (char in ["\n", "\t", ' ']):
            char = repr(char)
        print(f"Символ {char:<6}: {count:>3} шт. ({freq:.2f}%)")

    print("================================")