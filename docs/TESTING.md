# Testing Strategy — Project 2

## Overview

Testing verifies that the Caesar cipher implementation correctly encrypts, decrypts, and displays results.

## Test Categories

### 1. Functional Tests

- Program starts without errors.
- User can input text.
- Encryption produces output.
- Decryption produces output.
- Both outputs are displayed.

### 2. Encryption Tests

- Single word encryption.
- Sentence encryption.
- Uppercase handling.
- Lowercase handling.
- Mixed case handling.
- Spaces preserved.
- Numbers preserved.
- Punctuation preserved.

### 3. Decryption Tests

- Decryption recovers original plaintext.
- Decryption with correct shift.
- Uppercase decryption.
- Lowercase decryption.
- Mixed case decryption.
- Non-alphabetic characters preserved.

### 4. Round-Trip Tests

- encrypt(decrypt(ciphertext)) == ciphertext
- decrypt(encrypt(plaintext)) == plaintext

### 5. Boundary Tests

- Empty string.
- Single character.
- All uppercase.
- All lowercase.
- No letters (only numbers/punctuation).
- Very long string.

### 6. Shift Value Tests

- Shift of 0 (no change).
- Shift of 1.
- Shift of 13 (ROT13).
- Shift of 25.
- Shift of 26 (equivalent to 0).

### 7. Input Validation Tests

- Non-string input handling.
- Non-integer shift handling (if applicable).

## Test Execution

- Tests are documented in `tests/TEST_CASES.md`.
- Tests are executed manually or via test scripts.
- Results are recorded as PASS or FAIL.
- All mandatory tests must pass before claiming completion.

## Coverage

Each test case maps to one or more requirement IDs from `docs/REQUIREMENTS.md`.

## Rules

- Do not fabricate test results.
- Report actual pass/fail for each test.
- Fix failures before claiming completion.
