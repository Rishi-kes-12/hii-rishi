# Simple Feistel Cipher Implementation

def xor(a, b):
    return a ^ b

# Round function (F function)
def round_function(right, key):
    # Simple example: XOR right half with key
    return xor(right, key)

def feistel_encrypt(plaintext, keys):
    # Split 8-bit plaintext into two 4-bit halves
    left = (plaintext >> 4) & 0xF
    right = plaintext & 0xF

    print(f"Initial Left: {left:04b}, Right: {right:04b}")

    for i in range(len(keys)):
        new_left = right
        new_right = xor(left, round_function(right, keys[i]))
        left, right = new_left, new_right
        print(f"Round {i+1} -> Left: {left:04b}, Right: {right:04b}")

    # Combine halves
    ciphertext = (left << 4) | right
    return ciphertext


# Example Usage
keys = [0b0011, 0b0101, 0b0110, 0b0001]  # 4 round keys (4-bit each)
plaintext = 0b11001010  # 8-bit plaintext

print("Encryption Process:")
cipher = feistel_encrypt(plaintext, keys)
print(f"Ciphertext: {cipher:08b}")

