from functions_v2 import encryption, decryption, reading, writing
from stats import program_info, stats
from license import check_license
import alternatives as alt


def choose_method():
    print("===== Выбор метода шифрования =====")
    print("1 - Шифр Цезаря (по умолчанию)")
    print("2 - Перестановка символов (блок 4-8)")
    print("3 - Гаммирование (гамма 4-8)")
    print("4 - Шифр Виженера (ключ 4-8)")
    print("5 - Шифр Полибия (квадрат 6x6)")
    print("6 - Метод Playfair (таблица 6x6)")
    print("7 - Аффинный шифр")
    print("===================================")
    return input("Выберите номер метода: ").strip()


def run_operation(method, operation):
    method_names = {
        "1": "Шифр Цезаря",
        "2": "Перестановка символов",
        "3": "Гаммирование",
        "4": "Шифр Виженера",
        "5": "Шифр Полибия",
        "6": "Метод Playfair",
        "7": "Аффинный шифр",
    }

    if operation == "и":
        program_info(method_names.get(method, "Неизвестный метод"))
        return

    if operation == "ш":
        PlainText = reading()
        if PlainText is None:
            return

        if method == "1":
            Key = int(input("Введите ключ шифрования (число): "))
            CipherText = encryption(Key, PlainText)

        elif method == "2":
            raw = input("Введите перестановку индексов через пробел (например '2 0 3 1'): ")
            key = [int(x) for x in raw.split()]
            CipherText = alt.perm_encrypt(key, PlainText)

        elif method == "3":
            gamma = input("Введите гамму (от 4 до 8 символов): ")
            CipherText = alt.gamma_encrypt(gamma, PlainText)

        elif method == "4":
            keyword = input("Введите ключевое слово (от 4 до 8 символов): ")
            CipherText = alt.vigenere_encrypt(keyword, PlainText)

        elif method == "5":
            CipherText = alt.polybius_encrypt(PlainText)

        elif method == "6":
            keyword = input("Введите ключевое слово для таблицы Playfair: ")
            CipherText = alt.playfair_encrypt(keyword, PlainText)

        elif method == "7":
            a = int(input("Введите ключ a (взаимно прост с 33, например 5): "))
            b = int(input("Введите ключ b (смещение, например 8): "))
            CipherText = alt.affine_encrypt(a, b, PlainText)

        else:
            print("[-] Неверный метод")
            return

        writing(CipherText, operation)
        print("\n[+] Шифрование завершено\n")
        # stats(PlainText, "Исходный")
        # stats(CipherText, "Зашифрованный")

    elif operation == "р":
        CipherText = reading()
        if CipherText is None:
            return

        if method == "1":
            Key = int(input("Введите ключ шифрования (число): "))
            PlainText = decryption(Key, CipherText)

        elif method == "2":
            raw = input("Введите перестановку индексов через пробел (например '2 0 3 1'): ")
            key = [int(x) for x in raw.split()]
            PlainText = alt.perm_decrypt(key, CipherText)

        elif method == "3":
            gamma = input("Введите гамму (от 4 до 8 символов): ")
            PlainText = alt.gamma_decrypt(gamma, CipherText)
            
        elif method == "4":
            keyword = input("Введите ключевое слово (от 4 до 8 символов): ")
            PlainText = alt.vigenere_decrypt(keyword, CipherText)

        elif method == "5":
            PlainText = alt.polybius_decrypt(CipherText)

        elif method == "6":
            keyword = input("Введите ключевое слово для таблицы Playfair: ")
            PlainText = alt.playfair_decrypt(keyword, CipherText)

        elif method == "7":
            a = int(input("Введите ключ a: "))
            b = int(input("Введите ключ b: "))
            PlainText = alt.affine_decrypt(a, b, CipherText)

        else:
            print("[-] Неверный метод")
            return

        print("\n[+] Расшифрование завершено\n")
        writing(PlainText, operation)
        # stats(PlainText, "Исходный")
        # stats(CipherText, "Зашифрованный")

    elif operation == "а":
        CipherText = reading()
        if CipherText is None:
            return

        if method == "1":
            print("[-] Для Цезаря используйте отдельный скрипт криптоанализа или перебор ключей.")
        
        elif method == "2":
            block_size = int(input("Введите предполагаемый размер блока (4-8): "))
            key, text = alt.perm_cryptanalysis(CipherText, block_size)
            print(f"[+] Найденный ключ: {key}")
            print(f"[+] Предполагаемый текст:\n{text}")
        
        elif method == "3":
            gamma_len = int(input("Введите предполагаемую длину гаммы (4-8): "))
            gamma, text = alt.gamma_cryptanalysis(CipherText, gamma_len)
            print(f"[+] Найденная гамма: {repr(gamma)}")
            print(f"[+] Предполагаемый текст:\n{text}")
        
        elif method == "4":
            key_len = int(input("Введите предполагаемую длину ключа (4-8): "))
            key, text = alt.vigenere_cryptanalysis(CipherText, key_len)
            print(f"[+] Найденный ключ: {key}")
            print(f"[+] Предполагаемый текст:\n{text}")
        
        elif method == "5":
            text = alt.polybius_cryptanalysis(CipherText)
            print(f"[+] Расшифрованный текст:\n{text}")
        
        elif method == "6":
            alt.playfair_cryptanalysis(CipherText)
        
        elif method == "7":
            key, text = alt.affine_cryptanalysis(CipherText)
            print(f"[+] Найденный ключ (a, b): {key}")
            print(f"[+] Предполагаемый текст:\n{text}")
        
        else:
            print("[-] Неверный метод")

    else:
        print("[-] Выбрана неверная операция")


def main():
    if not check_license():
        return

    method = choose_method()
    operation = input(
        "Введите 'ш' для шифрования, 'р' для расшифрования, 'а' для криптоанализа, 'и' вывода информации: "
    ).strip()

    try:
        run_operation(method, operation)
        
    except ValueError as e:
        print(f"[-] Ошибка: {e}")


if __name__ == '__main__':
    main()
