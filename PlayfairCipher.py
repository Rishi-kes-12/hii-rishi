import string

def generate_key_matrix(key):
    
    key = key.upper().replace("J", "I")
    matrix_key = ""
    for char in key:
        if char not in matrix_key and char in string.ascii_uppercase:
            matrix_key += char

    
    for char in string.ascii_uppercase.replace("J", ""):
        if char not in matrix_key:
            matrix_key += char

    # Create 5x5 matrix
    matrix = [list(matrix_key[i:i+5]) for i in range(0, 25, 5)]
    return matrix

def find_position(matrix, char):
    if char == "J":
        char = "I"
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == char:
                return row, col
    return None

def playfair_encrypt(plaintext, key):
    matrix = generate_key_matrix(key)
    plaintext = plaintext.upper().replace("J", "I")
    # Remove spaces
    plaintext = "".join([c for c in plaintext if c in string.ascii_uppercase])

    # Break into digraphs
    digraphs = []
    i = 0
    while i < len(plaintext):
        a = plaintext[i]
        b = plaintext[i+1] if i+1 < len(plaintext) else "X"
        if a == b:
            digraphs.append(a + "X")
            i += 1
        else:
            digraphs.append(a + b)
            i += 2

    # Encrypt digraphs
    ciphertext = ""
    for a, b in digraphs:
        row_a, col_a = find_position(matrix, a)
        row_b, col_b = find_position(matrix, b)

        if row_a == row_b:  # Same row
            ciphertext += matrix[row_a][(col_a + 1) % 5]
            ciphertext += matrix[row_b][(col_b + 1) % 5]
        elif col_a == col_b:  # Same column
            ciphertext += matrix[(row_a + 1) % 5][col_a]
            ciphertext += matrix[(row_b + 1) % 5][col_b]
        else:  # Rectangle rule
            ciphertext += matrix[row_a][col_b]
            ciphertext += matrix[row_b][col_a]

    return ciphertext

# Example usage
key = "PLAYFAIR"
plaintext = "HELLO WORLD"
ciphertext = playfair_encrypt(plaintext, key)
print("Ciphertext:", ciphertext)