def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

if __name__ == "__main__":
    print("Caesar Cipher Tool")
    print("1. Encrypt")
    print("2. Decrypt")
    choice = input("\nEnter choice (1 or 2): ")
    text = input("Enter text: ")
    shift = int(input("Enter shift number (e.g. 3): "))

    if choice == "1":
        result = encrypt(text, shift)
        print(f"\nEncrypted text: {result}")
    elif choice == "2":
        result = decrypt(text, shift)
        print(f"\nDecrypted text: {result}")
    else:
        print("Invalid choice!")