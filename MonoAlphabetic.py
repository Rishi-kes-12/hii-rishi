def encrypt(text):
    cipherText = ""
    for i in range(len(text)):
        if text[i].isupper():
            x = (ord(text[i]) - ord('A') + 13) % 26 + ord('A')
            cipherText += chr(x)
        elif text[i].islower():
            x = (ord(text[i]) - ord('a') + 13) % 26 + ord('a')
            cipherText += chr(x)
        else:
            cipherText += text[i]

    return cipherText


def decrypt(cipherText):
    text = ""
    for i in range(len(cipherText)):
        if cipherText[i].isupper():
            x = (ord(cipherText[i]) - ord('A') - 13) % 26 + ord('A')
            text += chr(x)
        elif cipherText[i].islower():
            x = (ord(cipherText[i]) - ord('a') - 13) % 26 + ord('a')
            text += chr(x)
        else:
            text += cipherText[i]

    return text

plainText = input("Enter the plain text: ")
cipherText = encrypt(plainText)
decryptedText = decrypt(cipherText)

print("Plain Text - " + plainText)
print("Cipher Text - " + cipherText)
print("Decrypted Text - " + decryptedText)
