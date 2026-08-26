# Project 2 — Specification

## Project Title

Basic Encryption & Decryption

## Project Goal

Implement a simple encryption and decryption technique that demonstrates the fundamental mechanics of data obfuscation and the logical reversible process of decryption.

## Source of Truth

**Cyber Security P2.pdf** — DecodeLabs Industrial Training Kit, Batch 2026, Cyber Security Project 2.

## Scope

Build a program that:

1. Accepts user-provided plaintext input.
2. Encrypts the plaintext using a basic cipher (Caesar cipher or similar).
3. Decrypts the resulting ciphertext back to the original plaintext.
4. Displays both the encrypted and decrypted output to the user.

## Functional Requirements

| ID | Requirement | Status |
|----|------------|--------|
| FR-1 | Accept plaintext input from the user | Mandatory |
| FR-2 | Encrypt the input using Caesar cipher or similar basic logic | Mandatory |
| FR-3 | Decrypt the encrypted text back to original | Mandatory |
| FR-4 | Display encrypted output (ciphertext) | Mandatory |
| FR-5 | Display decrypted output (recovered plaintext) | Mandatory |
| FR-6 | Ensure encryption and decryption are reversible | Mandatory |
| FR-7 | Allow user to provide their own shift key (optional enhancement) | Optional |
| FR-8 | Implement Vigenère cipher as a more complex alternative (optional) | Optional |

## User Inputs

- **Plaintext**: The text to be encrypted.
- **Shift key** (if implemented): A numeric value determining the cipher shift.

## Processing

1. Read plaintext from user.
2. Apply encryption algorithm (e.g., Caesar cipher with shift).
3. Store or hold the ciphertext.
4. Apply decryption algorithm (reverse shift).
5. Verify decrypted text matches original plaintext.

## Outputs

- **Encrypted text (ciphertext)**: The obfuscated version of the input.
- **Decrypted text**: The recovered original text after decryption.

## Expected Behavior

- The user enters a text string.
- The program outputs the encrypted version of that text.
- The program then outputs the decrypted version, which must match the original input.
- The demonstration proves reversibility of the cipher.

## Key Skills Demonstrated

- Encryption concepts
- Logic building
- Data protection basics

## Constraints

- Must use a basic cipher (Caesar cipher or equivalent).
- Must demonstrate both encryption and decryption.
- Must display both outputs.
- No external security libraries or frameworks required.
- Keep implementation simple and educational.

## Success Criteria

- User can input text.
- Text is encrypted and ciphertext is displayed.
- Ciphertext is decrypted and plaintext is displayed.
- Decrypted text matches the original input.
- Program runs without errors.

## Out of Scope

- Modern cryptographic algorithms (AES, RSA, etc.)
- Network transmission security
- File-based encryption
- Database storage
- Authentication or authorization
- GUI/web interface (unless required by implementation choice)
- Production-grade security

## Mandatory vs Optional Summary

**Mandatory (must implement):**
- Plaintext input
- Basic encryption (Caesar cipher or similar)
- Decryption
- Display both outputs
- Reversibility

**Optional (may enhance):**
- User-selected shift key
- Vigenère cipher variant
