# Security — Project 2

## Purpose

This document provides the security context for Project 2's Caesar cipher implementation.

## What This Cipher Demonstrates

- The concept of **data obfuscation** — transforming readable data into an unreadable form.
- The concept of **reversibility** — legitimate recipients can recover the original data.
- The basic mechanics of **symmetric encryption** — same key encrypts and decrypts.
- **Logic building** — implementing a mathematical transformation on text.

## What This Cipher Does NOT Protect Against

- **Brute force attacks** — only 25 possible shifts; trivially breakable.
- **Frequency analysis** — letter frequency patterns are preserved.
- **Known-plaintext attacks** — if an attacker knows one plaintext-ciphertext pair, the key is revealed.
- **Modern threats** — network interception, malware, side-channel attacks.

## Educational vs Production Security

| Aspect | Caesar Cipher (Project 2) | Modern Cryptography |
|--------|--------------------------|-------------------|
| Key space | 25 possibilities | 2^128+ possibilities |
| Brute force | Trivial | Computationally infeasible |
| Frequency analysis | Effective | Mitigated |
| Use case | Education only | Real-world security |
| Algorithm | ~2000 years old | AES, ChaCha20, etc. |

**This implementation is for educational purposes only.** It must NOT be presented as providing real data protection.

## Input Validation

- Validate that input text is a string.
- Validate that the shift value (if user-provided) is a valid integer.
- Handle empty input gracefully.

## Key/Shift Validation

- Shift values outside 0-25 can be normalized using modulo 26.
- Non-numeric shift values should be rejected with a clear error message.

## Sensitive Data Handling

- No sensitive data should be stored persistently.
- No network transmission should occur.
- The program is a local demonstration only.

## Security Reminders

- Never use Caesar cipher for real encryption needs.
- Never store Caesar cipher "encrypted" data as if it were secure.
- Always use established cryptographic libraries for production applications.
