import string

# Generate a random substitution alphabet
def generate_key():
    alphabet = list(string.ascii_uppercase)
    shuffled = alphabet.copy()
    import random
    random.shuffle(shuffled)
    return dict(zip(alphabet, shuffled))

# Encrypt function
def encrypt(plaintext, key):
    plaintext = plaintext.upper()
    ciphertext = ""
    for char in plaintext:
        if char in key:
            ciphertext += key[char]
        else:
            ciphertext += char  # keep spaces/punctuation unchanged
    return ciphertext

# Decrypt function
def decrypt(ciphertext, key):
    reverse_key = {v: k for k, v in key.items()}
    plaintext = ""
    for char in ciphertext:
        if char in reverse_key:
            plaintext += reverse_key[char]
        else:
            plaintext += char
    return plaintext

# Example usage
key = generate_key()
print("Substitution Key:", key)

message = "HELLO WORLD"
encrypted = encrypt(message, key)
decrypted = decrypt(encrypted, key)

print("Original:", message)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
