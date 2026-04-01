import random
from math import gcd


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def generate_prime(start=100, end=300):
    while True:
        num = random.randint(start, end)
        if is_prime(num):
            return num


def generate_keys():
    p = generate_prime()
    q = generate_prime()
    
    while q == p:
        q = generate_prime()
    
    n = p * q
    phi = (p - 1) * (q - 1)

    
    e = random.randint(2, phi - 1)
    while gcd(e, phi) != 1:
        e = random.randint(2, phi - 1)

    
    d = pow(e, -1, phi)

    return ((e, n), (d, n))


def encrypt(public_key, plaintext):
    e, n = public_key
    cipher = [pow(ord(char), e, n) for char in plaintext]
    return cipher


def decrypt(private_key, ciphertext):
    d, n = private_key
    plain = [chr(pow(char, d, n)) for char in ciphertext]
    return ''.join(plain)


public_key, private_key = generate_keys()

message = input("enter the message:")
print("Original Message:", message)

encrypted_msg = encrypt(public_key, message)
print("Encrypted Message:", encrypted_msg)

decrypted_msg = decrypt(private_key, encrypted_msg)
print("Decrypted Message:", decrypted_msg)
