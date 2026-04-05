# PySafe-Vault

A secure, CLI-based password manager written in Python. It uses AES encryption (via the Fernet library) to store and retrieve your credentials safely in a local JSON file.

## Features
* **Strong Encryption:** Uses `cryptography.fernet` for symmetric AES encryption.
* **Deterministic Key Derivation:** Your master password is hashed with SHA-256 to create a unique encryption key.
* **Local Storage:** All data is stored locally in an indented JSON format for easy backups.
* **Simple CLI Interface:** Easy-to-use menu for adding and retrieving passwords.

## How It Works
1.  **Key Generation:** The program takes your master password and hashes it using SHA-256. This ensures that even if someone steals your `passwords.json`, they cannot decrypt it without the master password.
2.  **Encryption:** When saving a password, the script encrypts the plaintext using the Fernet key before writing it to disk.
3.  **Decryption:** When retrieving a password, the script reads the encrypted string and decrypts it back to plaintext using the same derived key.

## Prerequisites
* Python 3.x
* `cryptography` library
