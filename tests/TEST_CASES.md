# Test Cases — Project 2

## Legend

- **TC-XX**: Test case ID
- **REQ-XX**: Requirement ID from `docs/REQUIREMENTS.md`
- **Status**: PASS / FAIL / NOT RUN

---

## Functional Tests

### TC-01: Program Starts Without Errors

- **Requirement**: REQ-01
- **Purpose**: Verify program launches correctly.
- **Input**: Run `python src/main.py`
- **Expected Behavior**: Program starts and prompts for input.
- **Expected Output**: Prompt appears.
- **Pass Criteria**: No errors, prompt visible.

### TC-02: User Can Enter Text

- **Requirement**: REQ-01
- **Purpose**: Verify user input is accepted.
- **Input**: Enter "Hello" at prompt.
- **Expected Behavior**: Program receives and processes the text.
- **Expected Output**: Program proceeds to encryption.
- **Pass Criteria**: No errors, encryption runs.

### TC-03: Empty Input Handling

- **Requirement**: REQ-01
- **Purpose**: Verify program handles empty input gracefully.
- **Input**: Press Enter without typing text.
- **Expected Behavior**: Program handles empty string without crashing.
- **Expected Output**: Encrypted and decrypted outputs are empty or message indicates empty input.
- **Pass Criteria**: No crash, graceful handling.

---

## Encryption Tests

### TC-04: Basic Word Encryption

- **Requirement**: REQ-02
- **Purpose**: Verify a simple word is encrypted correctly.
- **Input**: "HELLO" with shift 3
- **Expected Behavior**: Each letter shifts by 3.
- **Expected Output**: "KHOOR"
- **Pass Criteria**: Output matches expected ciphertext.

### TC-05: Sentence Encryption

- **Requirement**: REQ-02
- **Purpose**: Verify a sentence with spaces is encrypted.
- **Input**: "HELLO WORLD" with shift 3
- **Expected Behavior**: Letters shift, spaces preserved.
- **Expected Output**: "KHOOR ZRUOG"
- **Pass Criteria**: Output matches expected ciphertext.

### TC-06: Lowercase Encryption

- **Requirement**: REQ-02
- **Purpose**: Verify lowercase letters are encrypted correctly.
- **Input**: "hello" with shift 3
- **Expected Behavior**: Lowercase letters shift within lowercase range.
- **Expected Output**: "khoor"
- **Pass Criteria**: Output is lowercase and correct.

### TC-07: Mixed Case Encryption

- **Requirement**: REQ-02
- **Purpose**: Verify mixed case is handled.
- **Input**: "Hello World" with shift 3
- **Expected Behavior**: Uppercase and lowercase shift independently.
- **Expected Output**: "Khoor Zruog"
- **Pass Criteria**: Case preserved, letters shifted correctly.

### TC-08: Numbers and Punctuation Preserved

- **Requirement**: REQ-02
- **Purpose**: Verify non-letter characters pass through.
- **Input**: "Hello, World! 123" with shift 3
- **Expected Behavior**: Letters shift, comma/exclamation/numbers unchanged.
- **Expected Output**: "Khoor, Zruog! 123"
- **Pass Criteria**: Non-letters unchanged.

---

## Decryption Tests

### TC-09: Basic Decryption

- **Requirement**: REQ-03
- **Purpose**: Verify decryption recovers original text.
- **Input**: "KHOOR" with shift 3
- **Expected Behavior**: Each letter shifts back by 3.
- **Expected Output**: "HELLO"
- **Pass Criteria**: Output matches original plaintext.

### TC-10: Sentence Decryption

- **Requirement**: REQ-03
- **Purpose**: Verify sentence decryption with spaces.
- **Input**: "KHOOR ZRUOG" with shift 3
- **Expected Behavior**: Letters shift back, spaces preserved.
- **Expected Output**: "HELLO WORLD"
- **Pass Criteria**: Output matches original plaintext.

### TC-11: Lowercase Decryption

- **Requirement**: REQ-03
- **Purpose**: Verify lowercase decryption.
- **Input**: "khoor" with shift 3
- **Expected Behavior**: Lowercase letters shift back.
- **Expected Output**: "hello"
- **Pass Criteria**: Output matches original.

### TC-12: Mixed Case Decryption

- **Requirement**: REQ-03
- **Purpose**: Verify mixed case decryption.
- **Input**: "Khoor Zruog" with shift 3
- **Expected Behavior**: Case preserved, letters shifted back.
- **Expected Output**: "Hello World"
- **Pass Criteria**: Output matches original.

---

## Display Tests

### TC-13: Encrypted Output Displayed

- **Requirement**: REQ-04
- **Purpose**: Verify ciphertext is shown to user.
- **Input**: "Hello" with shift 3
- **Expected Behavior**: Program displays encrypted text.
- **Expected Output**: Display shows "Khoor" (or similar label).
- **Pass Criteria**: Ciphertext visible in output.

### TC-14: Decrypted Output Displayed

- **Requirement**: REQ-05
- **Purpose**: Verify decrypted text is shown to user.
- **Input**: Encrypt "Hello" then display.
- **Expected Behavior**: Program displays decrypted text.
- **Expected Output**: Display shows "Hello" (or similar label).
- **Pass Criteria**: Plaintext visible in output.

---

## Round-Trip Tests

### TC-15: Round-Trip Basic

- **Requirement**: REQ-06
- **Purpose**: Verify encrypt then decrypt returns original.
- **Input**: "HELLO" with shift 3
- **Expected Behavior**: encrypt("HELLO", 3) = "KHOOR"; decrypt("KHOOR", 3) = "HELLO"
- **Expected Output**: "HELLO"
- **Pass Criteria**: Decrypted equals original.

### TC-16: Round-Trip Sentence

- **Requirement**: REQ-06
- **Purpose**: Verify round-trip with spaces and mixed case.
- **Input**: "Hello World" with shift 3
- **Expected Behavior**: encrypt then decrypt returns "Hello World"
- **Expected Output**: "Hello World"
- **Pass Criteria**: Decrypted equals original.

### TC-17: Round-Trip with Special Characters

- **Requirement**: REQ-06
- **Purpose**: Verify round-trip preserves non-letter characters.
- **Input**: "Hello, World! 123" with shift 3
- **Expected Behavior**: Non-letters preserved through round-trip.
- **Expected Output**: "Hello, World! 123"
- **Pass Criteria**: Decrypted equals original.

---

## Boundary Tests

### TC-18: Single Character Encryption/Decryption

- **Requirement**: REQ-02, REQ-03
- **Purpose**: Verify single character works.
- **Input**: "A" with shift 1
- **Expected Behavior**: "A" encrypts to "B", decrypts back to "A".
- **Expected Output**: "B" (encrypted), "A" (decrypted)
- **Pass Criteria**: Correct single character handling.

### TC-19: All Uppercase

- **Requirement**: REQ-02, REQ-03
- **Purpose**: Verify all-uppercase input.
- **Input**: "ABCDEFGHIJKLMNOPQRSTUVWXYZ" with shift 1
- **Expected Behavior**: Each letter shifts by 1.
- **Expected Output**: "BCDEFGHIJKLMNOPQRSTUVWXYZA"
- **Pass Criteria**: All letters shifted correctly.

### TC-20: All Lowercase

- **Requirement**: REQ-02, REQ-03
- **Purpose**: Verify all-lowercase input.
- **Input**: "abcdefghijklmnopqrstuvwxyz" with shift 1
- **Expected Behavior**: Each letter shifts by 1.
- **Expected Output**: "bcdefghijklmnopqrstuvwxyza"
- **Pass Criteria**: All letters shifted correctly.

### TC-21: No Letters Only Numbers and Punctuation

- **Requirement**: REQ-02, REQ-03
- **Purpose**: Verify non-letter input passes through unchanged.
- **Input**: "12345!@#$%" with shift 3
- **Expected Behavior**: All characters unchanged.
- **Expected Output**: "12345!@#$%"
- **Pass Criteria**: Output matches input exactly.

---

## Shift Value Tests

### TC-22: Shift of 0

- **Requirement**: REQ-02
- **Purpose**: Verify shift of 0 produces no change.
- **Input**: "Hello" with shift 0
- **Expected Behavior**: Text unchanged.
- **Expected Output**: "Hello"
- **Pass Criteria**: Output equals input.

### TC-23: Shift of 13 (ROT13)

- **Requirement**: REQ-02
- **Purpose**: Verify ROT13 works.
- **Input**: "Hello" with shift 13
- **Expected Behavior**: Standard ROT13 transformation.
- **Expected Output**: "Uryyb"
- **Pass Criteria**: Correct ROT13 output.

### TC-24: Shift of 25

- **Requirement**: REQ-02
- **Purpose**: Verify shift of 25 works.
- **Input**: "Hello" with shift 25
- **Expected Behavior**: Each letter shifts back by 1.
- **Expected Output**: "Gdkkn"
- **Pass Criteria**: Correct output.

---

## Optional Tests (If Implemented)

### TC-OPT-01: User-Selected Shift

- **Requirement**: REQ-OPT-01
- **Purpose**: Verify user can choose shift value.
- **Input**: Shift = 7, Text = "Hello"
- **Expected Behavior**: Encryption uses shift 7.
- **Expected Output**: "Olssv" (encrypted), "Hello" (decrypted)
- **Pass Criteria**: User shift is applied correctly.

### TC-OPT-02: Vigenère Cipher (If Implemented)

- **Requirement**: REQ-OPT-02
- **Purpose**: Verify Vigenère cipher works.
- **Input**: Text = "HELLO", Key = "KEY"
- **Expected Behavior**: Vigenère encryption applied.
- **Expected Output**: "RIJVS" (encrypted), "HELLO" (decrypted)
- **Pass Criteria**: Correct Vigenère output and round-trip.
