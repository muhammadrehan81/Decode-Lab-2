# CLAUDE.md — Project 2 Instructions

## Project Purpose

Project 2 is the DecodeLabs Cyber Security internship task on Basic Encryption & Decryption. It demonstrates mastery of fundamental cryptographic logic through a simple cipher implementation.

## Source of Truth

- **Cyber Security P2.pdf** is the authoritative source.
- This documentation set (all `.md` files) derives from the PDF.
- If any conflict arises between documentation and the PDF, the PDF wins.

## Development Rules

### Requirement-First Development

- Read every requirement in `docs/REQUIREMENTS.md` before writing code.
- Each feature must trace back to a requirement ID.
- Do not add features not specified in the requirements.

### Coding Standards

- Use clear, readable code.
- Avoid unnecessary complexity.
- Use descriptive variable and function names.
- Keep the implementation as simple as possible.
- Follow the architecture in `docs/ARCHITECTURE.md`.

### Security Considerations

- Read `docs/SECURITY.md` before any security-related decisions.
- This is an educational cipher, NOT modern cryptography.
- Do not claim or present the implementation as secure encryption.
- Handle user input safely.

### Testing Expectations

- Read `docs/TESTING.md` and `tests/TEST_CASES.md`.
- All mandatory test cases must pass before claiming completion.
- Do not fabricate test results.
- Run tests and report actual results.

### Verification Requirements

- After implementation, run all tests.
- Verify encryption produces expected ciphertext for known inputs.
- Verify decryption recovers original plaintext.
- Verify round-trip: encrypt then decrypt returns original.

### What NOT to Do

- Do NOT add unnecessary frameworks, libraries, or dependencies.
- Do NOT add databases, APIs, authentication, or cloud services.
- Do NOT modify the PDF.
- Do NOT modify any other project files.
- Do NOT add unrelated features.
- Do NOT claim completion without running and passing tests.

### Claiming Completion

Before claiming the project is complete, verify:

1. All mandatory requirements in `docs/REQUIREMENTS.md` are implemented.
2. All test cases in `tests/TEST_CASES.md` pass.
3. Encryption and decryption are reversible.
4. Both outputs are displayed.
5. No errors occur during execution.
