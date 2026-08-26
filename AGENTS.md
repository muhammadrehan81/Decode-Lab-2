# AGENTS.md — Coding Agent Instructions

## Project Boundaries

- **Project**: DecodeLabs Cyber Security — Project 2: Basic Encryption & Decryption.
- **Source of Truth**: `Cyber Security P2.pdf` in the workspace root.
- **Documentation**: All `.md` files in this workspace.
- **Source Code**: Only files in `src/` directory.

## Workspace Boundaries

- **Allowed**: `src/`, `tests/`, `docs/`, root `.md` files.
- **Do NOT modify**: `Cyber Security P2.pdf`, any Project 1 files, any files outside this workspace.
- **Do NOT create**: Files outside the established structure.

## Required Workflow

1. Read `SPEC.md` for project overview.
2. Read `docs/REQUIREMENTS.md` for detailed requirements.
3. Read `docs/ARCHITECTURE.md` for design.
4. Read `docs/ALGORITHM.md` for cipher details.
5. Read `docs/SECURITY.md` for security context.
6. Read `tests/TEST_CASES.md` for test expectations.
7. Implement according to the roadmap in `docs/ROADMAP.md`.
8. Test against `tests/TEST_CASES.md`.
9. Update `PROJECT_2_PRE_IMPLEMENTATION.md` status when done.

## Implementation Rules

- Follow the architecture exactly.
- Implement the Caesar cipher as specified in `docs/ALGORITHM.md`.
- Keep code simple and readable.
- Use only standard library modules.
- No external dependencies unless absolutely necessary.

## Testing Rules

- Run all test cases from `tests/TEST_CASES.md`.
- Do not fabricate test results.
- Report actual pass/fail for each test case.
- Fix failures before claiming completion.

## Security Rules

- This is an educational cipher, NOT production security.
- Do not claim the implementation provides real data protection.
- Validate user input.
- Do not expose sensitive data.

## Verification Rules

- Before claiming completion, run every test case.
- Verify encryption output matches expected values.
- Verify decryption recovers original plaintext.
- Verify round-trip: encrypt → decrypt returns original.
- Report actual test results.

## Requirement Traceability

- Every implemented feature must map to a requirement ID in `docs/REQUIREMENTS.md`.
- No feature should exist without a corresponding requirement.

## Safe File Modification Rules

- Only modify files in `src/` during implementation.
- Update test files in `tests/` only when adding test cases.
- Update documentation in `docs/` only when requirements change.
- Never modify the PDF.

## Stop/Report Behavior

Stop and report to the user if:

- A requirement is ambiguous.
- A requirement conflicts with another requirement.
- The PDF content is unclear.
- Tests cannot be run.
- An unexpected error occurs during testing.
- The implementation cannot satisfy a mandatory requirement.
