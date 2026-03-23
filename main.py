# Run → Register → Login → Upload (Encrypt) → View → Download (Decrypt) → Logout

import hashlib
import os

# ---------------- ENCRYPT / DECRYPT ----------------

def encrypt_data(data, key):
    encrypted = b""
    for byte in data:
        encrypted += bytes([(byte + key) % 256])
    return encrypted


def decrypt_data(data, key):
    decrypted = b""
    for byte in data:
        decrypted += bytes([(byte - key) % 256])
    return decrypted


# ---------------- MENU ----------------

def menu():
    print("\n----- Secure File Sharing System -----")
    print("1. Register")
    print("2. Login")
    print("3. Exit")


# ---------------- PASSWORD HASH ----------------

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ---------------- REGISTER ----------------

def register():
    username = input("Enter username: ")
    password = input("Enter password: ")
    password = hash_password(password)

    with open("users.txt", "a") as f:
        f.write(username + "," + password + "\n")

    print("✅ User registered successfully")


# ---------------- UPLOAD FILE ----------------

def upload_file(username):
    file_path = input("Enter full file path: ")

    if not os.path.exists(file_path):
        print("❌ File not found")
        return

    if not os.path.exists("storage"):
        os.mkdir("storage")

    file_name = os.path.basename(file_path)

    with open(file_path, "rb") as f:
        data = f.read()

    key = 5
    encrypted_data = encrypt_data(data, key)

    save_path = "storage/" + username + "_" + file_name

    with open(save_path, "wb") as f:
        f.write(encrypted_data)

    with open("files.txt", "a") as f:
        f.write(username + "," + file_name + "\n")

    print("✅ File uploaded & encrypted successfully")


# ---------------- VIEW MY FILES ----------------

def view_my_files(username):
    print("\n----- MY FILES -----")

    if not os.path.exists("files.txt"):
        print("No files uploaded yet")       
        return

    found = False

    with open("files.txt", "r") as f:
        for line in f:
            parts = line.strip().split(",")

            if len(parts) != 2:
                continue

            u, file_name = parts

            if u == username:
                print("•", file_name)
                found = True

    if not found:
        print("No files found for this user")


# ---------------- DOWNLOAD FILE ----------------

def download_file(username):
    file_name = input("Enter file name to download: ")

    encrypted_path = "storage/" + username + "_" + file_name

    if not os.path.exists(encrypted_path):
        print("❌ File not found")
        return

    with open(encrypted_path, "rb") as f:
        encrypted_data = f.read()

    key = 5
    decrypted_data = decrypt_data(encrypted_data, key)

    save_name = "downloaded_" + file_name

    with open(save_name, "wb") as f:
        f.write(decrypted_data)

    print("✅ File decrypted & downloaded as:", save_name)


# ---------------- DASHBOARD ----------------

def dashboard(username):
    while True:
        print("\n----- USER DASHBOARD -----")
        print("Welcome:", username)
        print("1. Upload File")
        print("2. View My Files")
        print("3. Download & Decrypt File")
        print("4. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            upload_file(username)

        elif choice == "2":
            view_my_files(username)

        elif choice == "3":
            download_file(username)

        elif choice == "4":
            print("Logged out successfully")
            break

        else:
            print("Invalid choice")



def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    password = hash_password(password)

    if not os.path.exists("users.txt"):
        print("❌ No users registered")
        return

    with open("users.txt", "r") as f:
        for line in f:
            parts = line.strip().split(",")

            if len(parts) != 2:
                continue

            u, p = parts

            if u == username and p == password:
                print("✅ Login successful")
                dashboard(username)
                return

    print("❌ Login failed")


# ---------------- MAIN LOOP ----------------

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        register()

    elif choice == "2":
        login()

    elif choice == "3":
        print("Exit")
        break

    else:
        print("Invalid choice")
