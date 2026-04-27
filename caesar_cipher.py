import os
def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

def brute_force(text):
    print("\n--- Brute Force Decryption ---")
    for shift in range (1, 26):
        print(f"Shift {shift:02d}: {decrypt(text, shift)}")
    print("------------------------------\n")

def process_file(filepath, shift, mode):
    if not os.path.exists(filepath):
        print(f"Error: File '{filepath}' not found.")
        return
        
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

        if mode == 'encrypt':
                processed_content = encrypt(content, shift)
                new_filepath = filepath + ".enc"
        elif mode == 'decrypt':
                processed_content = decrypt(content, shift)
                new_filepath = filepath + ".dec"
        with open(new_filepath, 'w', encoding = 'utf-8') as f:
                f.write(processed_content)

        print(f"Success! file saved to: {new_filepath}")
    except Exception as e:
            print(f"Error processing file: {e}")

def main():
    while True:
        print("\n" + "+"*30)
        print("    Advance Caesar Cipher")
        print("="*30)
        print("1. Encrypt text")
        print("2. Decrypt text")
        print("3. Brute force text")
        print("4. Encrypt File")
        print("5. Decrypt file")
        print("6. exit")

        choice = input("\n Select an option (1-6): ").strip()

        if choice in ('1', '2'):
            mode_str = 'encrypt' if choice == '1' else 'decrypt'
            text = input(f"Enter text to {mode_str}: ")
            try:
                shift = int(input("Enter shift value: "))
                result = encrypt(text, shift) if choice == '1' else decrypt(text, shift)
                print(f"\nResult: {result}")
            except ValueError:
                print("Error: Shift value must be an integer.")
        elif choice == '3':
            text = input("Enter text to brute force decrypt: ")
            brute_force(text)
        elif choice in ('4', '5'):
            mode_str = 'encrypt' if choice == '4' else 'decrypt'
            filepath = input(f"Enter path to file to {mode_str}: ").strip()
            try:
                shift = int(input("Enter shift value: "))
                process_file(filepath, shift, mode_str)
            except ValueError:
                print("Error: Shift value must be an integer.")
        elif choice == '6':
            print("Exiting program.")
            break
        else:
            print("Invalid choice: Choose a valid option")
    
if __name__ == "__main__":
    main()