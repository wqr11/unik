from functions_v2 import decryption, reading, writing

ciphertext = reading()

voc = [' и ',' в ',' не ',' на ',' что ',' по ',' к ',' но ',' у ',' как ']

def finding(word, ciphertext):
    for i in range(len(ciphertext)-len(word)):
        g = [ord(ciphertext[i+j])-ord(word[j]) for j in range(len(word))]
        s = 0
        for k in range(len(g)):
            if g[k] == g[0]:
                s +=1
        if s == len(g):
            return g[0]

found = False
for word in voc:
    key = finding(word, ciphertext)
    if key is not None:
        print(f"\n[+] Найден предполагаемый ключ: {key}")
        decrypted_text = decryption(key, ciphertext)
        print("Расшифрованный текст:\n", decrypted_text)
        found = True
        break

if not found:
    print("[-] Не удалось подобрать ключ по словарю вероятных слов.")