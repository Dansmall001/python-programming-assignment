# caesar_cipher.py - Client 18

def encrypt(plain_text, steps):
    output_string = ""
    for char in plain_text:
        # Uppercase alphabet logic matching standard ASCII shifts
        if char.isupper():
            numeric_ascii = ord(char)
            shifted_ascii = numeric_ascii + steps
            if shifted_ascii > ord('Z'):
                shifted_ascii = shifted_ascii - 26
            output_string = output_string + chr(shifted_ascii)
        # Lowercase alphabet logic matching standard ASCII shifts
        elif char.islower():
            numeric_ascii = ord(char)
            shifted_ascii = numeric_ascii + steps
            if shifted_ascii > ord('a') + 25:
                shifted_ascii = shifted_ascii - 26
            output_string = output_string + chr(shifted_ascii)
        else:
            # Leave punctuation, symbols, and spaces alone
            output_string = output_string + char
    return output_string

def decrypt(cipher_text, steps):
    # To decode, we shift backward by passing a negative step value
    return encrypt(cipher_text, -steps)

def main():
    print("🌟🌟🌟🌟🌟")
    print("Caesar Cipher Security Converter")
    print("🌟🌟🌟🌟🌟")
    
    user_msg = input("Type your raw message string here: ")
    shift_key = int(input("Type your encryption shift offset integer: "))
    
    encrypted_msg = encrypt(user_msg, shift_key)
    print("Encrypted string result: " + encrypted_msg)
    
    decrypted_msg = decrypt(encrypted_msg, shift_key)
    print("Decrypted backup verification: " + decrypted_msg)

if __name__ == '__main__':
    main()
