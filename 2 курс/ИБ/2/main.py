import string
from functions import encryption, decryption
from common import check_license, about, reading, writing, stats

# английские буквы, цифры, знаки препинания и пробел
alpha = string.ascii_letters + string.digits + string.punctuation + " "

check_license()
about("шифр Цезаря (вариант 1)")
op = input("'ш' - шифрование, 'р' - расшифрование: ").strip()
if op not in ("ш", "р"):
    raise SystemExit("Выбрана неверная операция")
key = int(input("Введите ключ: "))
text = reading()
result = (encryption if op == "ш" else decryption)(key, text, alpha)
writing(result)
stats("Входной текст", text)
stats("Выходной текст", result)