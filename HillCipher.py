key = [
    [3, 3],
    [2, 5]
]

msg = input("Enter your message: ").upper()

if len(msg) % 2 != 0:
    msg += 'X'  

ciphertext = ""

for i in range(0, len(msg), 2):
    x = ord(msg[i]) - ord('A')
    y = ord(msg[i+1]) - ord('A')

    c1 = (key[0][0] * x + key[0][1] * y) % 26
    c2 = (key[1][0] * x + key[1][1] * y) % 26

    ciphertext += chr(c1 + ord('A'))
    ciphertext += chr(c2 + ord('A'))

key_inv = [
    [15, 17],
    [20, 9]
]

plaintext = ""

for i in range(0, len(ciphertext), 2):
    x = ord(ciphertext[i]) - ord('A')
    y = ord(ciphertext[i+1]) - ord('A')

    p1 = (key_inv[0][0] * x + key_inv[0][1] * y) % 26
    p2 = (key_inv[1][0] * x + key_inv[1][1] * y) % 26

    plaintext += chr(p1 + ord('A'))
    plaintext += chr(p2 + ord('A'))

print("Ciphertext:", ciphertext)
print("Plaintext:", plaintext)