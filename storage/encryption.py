def encrypt_text(text, key):
    encrypted = ""
    for char in text:
        encrypted += chr(ord(char) + key)
    return encrypted


def decrypt_text(text, key):
    decrypted = ""
    for char in text:
        decrypted += chr(ord(char) - key)
    return decrypted
