# Algorithm — Caesar Cipher

## Overview

The Caesar cipher is a substitution cipher where each letter in the plaintext is shifted a fixed number of positions down the alphabet.

## Parameters

- **Plaintext**: The original text to encrypt.
- **Shift (Key)**: A numeric value determining how many positions each character shifts.
- **Ciphertext**: The encrypted text.

## Encryption Process

For each character in the plaintext:

1. If the character is a letter (a-z or A-Z):
   - Determine its position in the alphabet (a=0, b=1, ..., z=25).
   - Add the shift value to its position.
   - Wrap around using modulo 26 if the result exceeds 25.
   - Convert back to a character.
2. If the character is not a letter:
   - Leave it unchanged (spaces, numbers, punctuation pass through).

### Formula

```
encrypted_char = (original_char_position + shift) mod 26
```

### Example

- **Plaintext**: "HELLO"
- **Shift**: 3
- **Encryption**:
  - H (7) + 3 = 10 → K
  - E (4) + 3 = 7 → H
  - L (11) + 3 = 14 → O
  - L (11) + 3 = 14 → O
  - O (14) + 3 = 17 → R
- **Ciphertext**: "KHOOR"

## Decryption Process

For each character in the ciphertext:

1. If the character is a letter:
   - Determine its position in the alphabet.
   - Subtract the shift value from its position.
   - If the result is negative, add 26 (wrap around).
   - Convert back to a character.
2. If not a letter:
   - Leave unchanged.

### Formula

```
decrypted_char = (encrypted_char_position - shift + 26) mod 26
```

### Example

- **Ciphertext**: "KHOOR"
- **Shift**: 3
- **Decryption**:
  - K (10) - 3 = 7 → H
  - H (7) - 3 = 4 → E
  - O (14) - 3 = 11 → L
  - O (14) - 3 = 11 → L
  - R (17) - 3 = 14 → O
- **Plaintext**: "HELLO"

## Reversibility

The Caesar cipher is fully reversible. Encrypting with shift `n` and then decrypting with the same shift `n` always recovers the original plaintext.

```
decrypt(encrypt(text, shift), shift) == text
```

## Character Handling

| Character Type | Encryption Behavior | Decryption Behavior |
|---------------|--------------------|--------------------|
| Uppercase letter (A-Z) | Shift within A-Z range | Reverse shift within A-Z range |
| Lowercase letter (a-z) | Shift within a-z range | Reverse shift within a-z range |
| Space | Passed through unchanged | Passed through unchanged |
| Digit (0-9) | Passed through unchanged | Passed through unchanged |
| Punctuation | Passed through unchanged | Passed through unchanged |

## Edge Cases

- **Shift of 0**: Text remains unchanged.
- **Shift of 26**: Text remains unchanged (full alphabet cycle).
- **Shift > 26**: Equivalent to shift mod 26.
- **Negative shift**: Equivalent to positive shift in the opposite direction.
- **Empty string**: Returns empty string.
- **Single character**: Returns single shifted character.

## Known Limitations

- Not secure for real-world use.
- Only 25 possible shifts (trivially breakable by brute force).
- Preserves letter frequency patterns.
- Does not hide linguistic structure.
