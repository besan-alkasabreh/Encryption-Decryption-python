import base64
import getpass
import hashlib
import string

def results_file(text):
    encoded = base64.b64encode(text.encode('utf-8')).decode('utf-8')
    with open("Storage-file.txt", 'a', encoding="utf-8") as file:
        file.write(encoded + "\n")

def vigenere_encrypt(text, key):
    result = ""
    key = key.lower()
    key_length = len(key)
    key_catalogue = [ord(k) - ord('a') for k in key]

    for i, char in enumerate(text):
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = key_catalogue[i % key_length]
            encrypted_char = chr((ord(char) - base + shift) % 26 + base)
            result += encrypted_char
        else:
            result += char  
    return result

def vigenere_decrypt(text, key):
    result = ""
    key = key.lower()
    key_length = len(key)
    key_catalogue = [ord(k) - ord('a') for k in key]

    for i, char in enumerate(text):
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = key_catalogue[i % key_length]
            decrypted_char = chr((ord(char) - base - shift) % 26 + base)
            result += decrypted_char
        else:
            result += char
    return result

def is_valid_text(text):
    allowed_chars = string.ascii_letters + " "
    for char in text:
        if char not in allowed_chars:
            return False
    return True

def get_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

def base64_encrypt(text):
    text_bytes = text.encode('utf-8')
    encoded_bytes = base64.b64encode(text_bytes)
    return encoded_bytes.decode('utf-8')

def base64_decrypt(text):
    try:
        text_bytes = text.encode('utf-8')
        decoded_bytes = base64.b64decode(text_bytes)
        return decoded_bytes.decode('utf-8')
    except Exception as e:
        return f"Decoding error: {e}"
def main():
    print("=== Simple Encryption and Decryption Program ===")
    while True:
        print("\n1. Vigenère Cipher Encryption/Decryption")
        print("2. Base64 Encoding/Decoding")
        print("3. SHA-256 Hashing")
        print("0. Exit")

        choice = input("Select an option (0-3): ").strip()

        if choice == "0":
            print("Thanks for using the program. Goodbye!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice, please try again.")
            continue

        if choice == "3":
            text = input("Enter text to hash using SHA-256: ")
            hashed = get_hash(text)
            print("Hashed text (cannot be decrypted):", hashed)
            results_file("SHA-256 Hashed: " + hashed)

        else:
            operation = input("Do you want to (E)ncrypt or (D)ecrypt? ").lower()
            if operation not in ('e', 'd'):
                print("Invalid operation choice, please try again.")
                continue

            text = input("Enter text: ")

            if not is_valid_text(text):
                print("Error: Only letters and spaces are allowed in the text.")
                continue

            if choice == "1":
                key1 = getpass.getpass("Enter the key (letters only): ").strip()
                key2 = getpass.getpass("Confirm the key: ").strip()

                if key1 != key2:
                    print("Error: Keys do not match. Please try again.")
                    continue

                if not is_valid_text(key1) or len(key1) == 0:
                    print("Error: Key must contain letters only and cannot be empty.")
                    continue

                if operation == 'e':
                    result = vigenere_encrypt(text, key1)
                    print("Encrypted text:", result)
                    results_file("Vigenère Encrypted: " + result)
                else:
                    result = vigenere_decrypt(text, key1)
                    print("Decrypted text:", result)
                    results_file("Vigenère Decrypted: " + result)

            elif choice == "2":
                if operation == 'e':
                    result = base64_encrypt(text)
                    print("Encoded text:", result)
                    results_file("Base64 Encoded: " + result)
                else:
                    result = base64_decrypt(text)
                    print("Decoded text:", result)
                    results_file("Base64 Decoded: " + result)

if __name__ == "__main__":
    main()
