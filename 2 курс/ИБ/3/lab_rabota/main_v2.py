from functions_v2 import encryption, decryption, reading, writing
from stats import program_info, stats
from license import *

def main ():
    if (not check_license()):
        return

    Key = int(input("Введите ключ шифрования: "))

    operation = str(input("Введите 'ш' для шифрования, 'р' для расшифрования, 'и' для вывода информации: "))

    if operation == 'ш':
        PlainText = reading()
        CipherText = encryption(Key, PlainText)
        writing(CipherText, operation)
        print("\n[+] Шифрование завершено\n")
        stats(PlainText, "Исходный")
        stats(CipherText, "Зашифрованный")

    elif operation == 'р': # если необходимо расшифровать текст
        CipherText = reading()
        PlainText = decryption(Key, CipherText)
        print("\n[+] Расшифрование завершено\n")
        writing(PlainText, operation)
        stats(PlainText, "Исходный")
        stats(CipherText, "Зашифрованный")

    elif operation == "и":
        program_info()

    else:
        print("[-] Выбрана неверная операция") # если введена неверная операция

if __name__ == '__main__':
    main()