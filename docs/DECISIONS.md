# Design Decisions — Project 2

## Decision 1: Caesar Cipher as Baseline

- **Decision**: Use Caesar cipher as the primary encryption technique.
- **Reason**: The PDF explicitly suggests "Caesar cipher or similar." Caesar cipher is the simplest cipher that satisfies all requirements.
- **Alternatives considered**: Vigenère cipher (more complex, optional enhancement), Atbash cipher (simpler but less educational).
- **Trade-off**: Caesar cipher is simple to implement and understand. Vigenère is more interesting but adds complexity.
- **Assumption**: Caesar cipher satisfies the "basic logic" requirement in the PDF.

## Decision 2: Python as Implementation Language

- **Decision**: Implement in Python.
- **Reason**: Simple, readable, standard library sufficient, widely used for educational projects.
- **Alternatives considered**: JavaScript, Java, C.
- **Trade-off**: Python is the simplest to implement and test quickly.
- **Assumption**: Python is acceptable for this assignment. If another language is required, it can be adapted.

## Decision 3: Console-Based Interface

- **Decision**: Use console input/output, no GUI or web interface.
- **Reason**: The PDF does not specify any interface requirements. Console is the simplest.
- **Alternatives considered**: Web interface, GUI.
- **Trade-off**: Console is minimal but sufficient to demonstrate the concepts.
- **Assumption**: Console-based interaction satisfies the project requirements.

## Decision 4: Standard Library Only

- **Decision**: Use only Python standard library modules.
- **Reason**: No external dependencies needed for a Caesar cipher.
- **Trade-off**: No convenience libraries, but the implementation is simple enough not to need them.
- **Assumption**: External dependencies are not required unless the PDF specifies otherwise.

## Decision 5: Default Shift Value

- **Decision**: Use a default shift of 3 if no user shift is provided.
- **Reason**: Classic Caesar cipher traditionally uses shift 3.
- **Alternatives considered**: Random shift, user-must-provide shift.
- **Trade-off**: Default shift simplifies the basic flow while still allowing user customization.
- **Assumption**: A default shift of 3 is appropriate for the basic implementation.

## Decision 6: Non-Letter Characters Passed Through

- **Decision**: Non-alphabetic characters (spaces, numbers, punctuation) remain unchanged during encryption and decryption.
- **Reason**: Standard Caesar cipher behavior. Simplifies implementation.
- **Trade-off**: May not be as realistic as full-character shifting, but is the standard educational approach.
- **Assumption**: This is the expected behavior for a basic Caesar cipher.
