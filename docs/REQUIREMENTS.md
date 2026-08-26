# Requirements — Project 2

## Source

All requirements derived from **Cyber Security P2.pdf** (DecodeLabs Industrial Training Kit, Batch 2026, Cyber Security Project 2).

---

## Mandatory Requirements

### REQ-01: Plaintext Input

- **Description**: The program must accept plaintext text input from the user.
- **Source**: PDF — "Encrypt user text using a basic logic"
- **Status**: Mandatory
- **Acceptance Criteria**: User can provide a text string as input.
- **Verification**: Run program, enter text, confirm program receives it.

### REQ-02: Basic Encryption

- **Description**: The program must encrypt the user's input text using a basic logic such as Caesar cipher or similar.
- **Source**: PDF — "Encrypt user text using a basic logic (Caesar cipher or similar)"
- **Status**: Mandatory
- **Acceptance Criteria**: Given plaintext and a shift value, the program produces valid ciphertext.
- **Verification**: Compare encrypted output against known Caesar cipher results.

### REQ-03: Decryption

- **Description**: The program must decrypt the encrypted text back to the original plaintext.
- **Source**: PDF — "Decrypt the encrypted text"
- **Status**: Mandatory
- **Acceptance Criteria**: Decrypted output matches the original plaintext input.
- **Verification**: Run decryption on ciphertext, compare result to original input.

### REQ-04: Display Encrypted Output

- **Description**: The program must display the encrypted output (ciphertext) to the user.
- **Source**: PDF — "Display both encrypted and decrypted output"
- **Status**: Mandatory
- **Acceptance Criteria**: Ciphertext is shown to the user after encryption.
- **Verification**: Observe ciphertext displayed in output.

### REQ-05: Display Decrypted Output

- **Description**: The program must display the decrypted output (recovered plaintext) to the user.
- **Source**: PDF — "Display both encrypted and decrypted output"
- **Status**: Mandatory
- **Acceptance Criteria**: Recovered plaintext is shown to the user after decryption.
- **Verification**: Observe plaintext displayed in output matching original input.

### REQ-06: Reversibility

- **Description**: The encryption process must be reversible — decrypting the ciphertext must recover the original plaintext exactly.
- **Source**: PDF — "the logical reversible process of decryption"
- **Status**: Mandatory
- **Acceptance Criteria**: encrypt(plaintext) → ciphertext; decrypt(ciphertext) → plaintext.
- **Verification**: Round-trip test: encrypt then decrypt, compare to original.

---

## Optional Requirements

### REQ-OPT-01: User-Selected Shift Key

- **Description**: Allow the user to choose their own shift key value.
- **Source**: PDF Conclusion — "allowing the user to choose their own 'shift key'"
- **Status**: Optional
- **Acceptance Criteria**: User can input a numeric shift, and encryption uses that shift.
- **Verification**: Encrypt with different shifts, verify different ciphertexts produced.

### REQ-OPT-02: Vigenère Cipher Variant

- **Description**: Implement a slightly more complex Vigenère cipher as an alternative or enhancement.
- **Source**: PDF Conclusion — "trying to implement a slightly more complex Vigenère cipher"
- **Status**: Optional
- **Acceptance Criteria**: Vigenère encryption and decryption work correctly with a keyword.
- **Verification**: Encrypt and decrypt known Vigenère examples.

---

## Requirement Traceability Matrix

| Requirement | Spec Section | Architecture | Algorithm | Tests |
|-------------|-------------|-------------|-----------|-------|
| REQ-01 | SPEC.md §Functional Requirements | ARCHITECTURE.md §Input Layer | — | TC-01, TC-02, TC-03 |
| REQ-02 | SPEC.md §Functional Requirements | ARCHITECTURE.md §Encryption Layer | ALGORITHM.md §Encryption | TC-04, TC-05, TC-06, TC-07 |
| REQ-03 | SPEC.md §Functional Requirements | ARCHITECTURE.md §Decryption Layer | ALGORITHM.md §Decryption | TC-09, TC-10, TC-11, TC-12 |
| REQ-04 | SPEC.md §Outputs | ARCHITECTURE.md §Output Layer | — | TC-11, TC-12 |
| REQ-05 | SPEC.md §Outputs | ARCHITECTURE.md §Output Layer | — | TC-13, TC-14 |
| REQ-06 | SPEC.md §Expected Behavior | ARCHITECTURE.md §Data Flow | ALGORITHM.md §Reversibility | TC-15, TC-16, TC-17 |
| REQ-OPT-01 | SPEC.md §Optional | ARCHITECTURE.md §Input Layer | ALGORITHM.md §Shift | TC-OPT-01 |
| REQ-OPT-02 | SPEC.md §Optional | ARCHITECTURE.md §Alternative | ALGORITHM.md §Vigenère | TC-OPT-02 |
