"""Caesar cipher encryption and decryption module.

Implements the Caesar cipher as documented in docs/ALGORITHM.md.
This is an educational cipher and NOT modern secure cryptography.
"""

DEFAULT_SHIFT = 3


def encrypt(plaintext: str, shift: int = DEFAULT_SHIFT) -> str:
    """Encrypt plaintext using Caesar cipher.

    Args:
        plaintext: The text to encrypt.
        shift: Number of positions to shift each letter (default: 3).

    Returns:
        The encrypted ciphertext.
    """
    result = []
    for char in plaintext:
        if char.isupper():
            shifted = (ord(char) - ord('A') + shift) % 26
            result.append(chr(shifted + ord('A')))
        elif char.islower():
            shifted = (ord(char) - ord('a') + shift) % 26
            result.append(chr(shifted + ord('a')))
        else:
            result.append(char)
    return ''.join(result)


def decrypt(ciphertext: str, shift: int = DEFAULT_SHIFT) -> str:
    """Decrypt ciphertext using Caesar cipher.

    Args:
        ciphertext: The text to decrypt.
        shift: Number of positions to reverse-shift each letter (default: 3).

    Returns:
        The decrypted plaintext.
    """
    result = []
    for char in ciphertext:
        if char.isupper():
            shifted = (ord(char) - ord('A') - shift + 26) % 26
            result.append(chr(shifted + ord('A')))
        elif char.islower():
            shifted = (ord(char) - ord('a') - shift + 26) % 26
            result.append(chr(shifted + ord('a')))
        else:
            result.append(char)
    return ''.join(result)
