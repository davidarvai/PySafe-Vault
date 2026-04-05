import json
import base64
from cryptography.fernet import Fernet
import hashlib

FILE = "passwords.json"

# Generate encryption key from master password
def generate_key(master_password):
    return base64.urlsafe_b64encode(
        hashlib.sha256(master_password.encode()).digest()
    )

# Load stored data from file
def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {}

# Save data to file
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Add a new password entry
def add_password(fernet, data):
    site = input("Enter site: ")
    username = input("Enter username: ")
    password = input("Enter password: ")

    encrypted_password = fernet.encrypt(password.encode()).decode()

    data[site] = {
        "username": username,
        "password": encrypted_password
    }

    save_data(data)
    print("✅ Password saved successfully!")

# Retrieve and decrypt password
def get_password(fernet, data):
    site = input("Enter site: ")

    if site in data:
        encrypted_password = data[site]["password"]
        decrypted_password = fernet.decrypt(encrypted_password.encode()).decode()

        print(f"Username: {data[site]['username']}")
        print(f"Password: {decrypted_password}")
    else:
        print("❌ Entry not found.")

# Main application loop
def main():
    print("Program started...")  # Debug message

    master_password = input("Enter master password: ")
    key = generate_key(master_password)
    fernet = Fernet(key)

    data = load_data()

    while True:
        print("\n===== Password Manager =====")
        print("1. Add password")
        print("2. Retrieve password")
        print("3. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            add_password(fernet, data)
        elif choice == "2":
            get_password(fernet, data)
        elif choice == "3":
            print("Exiting program...")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()