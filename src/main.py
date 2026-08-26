"""Project 2 — Basic Encryption & Decryption.

Entry point for the Caesar cipher demonstration program.
Reads user input, encrypts it, decrypts it, and displays both results.
"""

from cipher import encrypt, decrypt

DEFAULT_SHIFT = 3


def main() -> None:
    """Run the encryption/decryption demonstration."""
    plaintext = input("Enter text to encrypt: ")

    ciphertext = encrypt(plaintext, DEFAULT_SHIFT)
    recovered = decrypt(ciphertext, DEFAULT_SHIFT)

    print(f"Encrypted: {ciphertext}")
    print(f"Decrypted: {recovered}")


if __name__ == "__main__":
    main()
