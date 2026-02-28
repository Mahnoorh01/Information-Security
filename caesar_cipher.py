def caesar_encrypt(text, shift):
    """
    Encrypts the given text using Caesar Cipher.
    Only alphabetic characters are shifted.
    Spaces and special characters remain unchanged.
    """
    encrypted_text = ""

    for char in text:
        if char.isalpha():  # Check if the character is a letter
            if char.isupper():
                # Shift uppercase letters
                encrypted_text += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                # Shift lowercase letters
                encrypted_text += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            # Keep special characters and spaces unchanged
            encrypted_text += char

    return encrypted_text


def caesar_decrypt(ciphertext, shift):
    """
    Decrypts the given ciphertext using Caesar Cipher.
    """
    return caesar_encrypt(ciphertext, -shift)


# Main Program
if __name__ == "__main__":
    message = input("Enter your message: ")
    shift_value = int(input("Enter shift value: "))

    encrypted = caesar_encrypt(message, shift_value)
    print("Encrypted Text:", encrypted)

    decrypted = caesar_decrypt(encrypted, shift_value)
    print("Decrypted Text:", decrypted)