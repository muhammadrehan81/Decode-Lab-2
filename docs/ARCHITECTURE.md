# Architecture — Project 2

## Overview

A simple single-file or small-module program with four layers: input, encryption, decryption, and output.

## Data Flow

```
User Input → [Input Layer] → Plaintext
Plaintext → [Encryption Layer] → Ciphertext
Ciphertext → [Decryption Layer] → Recovered Plaintext
Ciphertext + Recovered Plaintext → [Output Layer] → Display
```

## Components

### Input Layer

- **Responsibility**: Read plaintext from user via standard input.
- **Input**: None (reads from stdin).
- **Output**: Plaintext string.
- **Requirements satisfied**: REQ-01

### Encryption Layer

- **Responsibility**: Transform plaintext into ciphertext using Caesar cipher.
- **Input**: Plaintext string, shift value.
- **Output**: Ciphertext string.
- **Requirements satisfied**: REQ-02
- **Algorithm**: See `docs/ALGORITHM.md`.

### Decryption Layer

- **Responsibility**: Transform ciphertext back into plaintext.
- **Input**: Ciphertext string, shift value.
- **Output**: Recovered plaintext string.
- **Requirements satisfied**: REQ-03, REQ-06
- **Algorithm**: See `docs/ALGORITHM.md` (reverse of encryption).

### Output Layer

- **Responsibility**: Display results to the user.
- **Input**: Ciphertext and recovered plaintext.
- **Output**: Console display.
- **Requirements satisfied**: REQ-04, REQ-05

## File Structure (Planned)

```
src/
├── main.py          # Entry point, orchestrates the flow
├── cipher.py        # Encryption and decryption functions
└── utils.py         # Input/output helpers (if needed)
```

## Design Principles

- **Simplicity**: Minimal files, no unnecessary abstractions.
- **Standard library only**: No external dependencies required.
- **Reversibility**: Encrypt and decrypt are exact inverses.
- **Clarity**: Each function does one thing.

## Technology

- **Language**: Python (simple, readable, standard library sufficient).
- **No frameworks**: No Flask, Django, FastAPI, etc.
- **No databases**: No storage required.
- **No external dependencies**: Only Python standard library.
