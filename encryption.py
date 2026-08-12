def encrypt(text, shift):
    encrypted = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            encrypted += chr((ord(char) - base + shift) % 26 + base)
        else:
            encrypted += char

    return encrypted


def decrypt(text, shift):
    return encrypt(text, -shift)


# Get input from user
text = input("Enter the text: ")
shift = int(input("Enter the shift key: "))

# Encrypt the text
encrypted_text = encrypt(text, shift)

# Decrypt the encrypted text
decrypted_text = decrypt(encrypted_text, shift)

# Display results
print("\n--- Results ---")
print("Original Text  :", text)
print("Encrypted Text :", encrypted_text)
print("Decrypted Text :", decrypted_text)