# User Experience — Project 2

## Overview

The program is a simple console-based tool. The user provides text, the program encrypts and decrypts it, and displays both results.

## User Flow

```
1. Program starts
2. User is prompted to enter text
3. User types plaintext and presses Enter
4. Program encrypts the text
5. Program displays: "Encrypted: <ciphertext>"
6. Program decrypts the ciphertext
7. Program displays: "Decrypted: <plaintext>"
8. Program ends
```

## Prompt Examples

### Basic Flow

```
Enter text to encrypt: Hello World
Encrypted: Khoor Zruog
Decrypted: Hello World
```

### With User-Selected Shift (Optional)

```
Enter shift value (1-25): 5
Enter text to encrypt: Hello World
Encrypted: Mjqqt Btwqi
Decrypted: Hello World
```

### Empty Input

```
Enter text to encrypt: 
Encrypted: 
Decrypted: 
```

### Numbers and Punctuation

```
Enter text to encrypt: Hello, World! 123
Encrypted: Khoor, Zruog! 123
Decrypted: Hello, World! 123
```

## Error Messages

### Invalid Shift Value (Optional)

```
Enter shift value (1-25): abc
Error: Shift must be a number between 1 and 25.
```

### Shift Out of Range (Optional)

```
Enter shift value (1-25): 30
Error: Shift must be a number between 1 and 25.
```

## Display Format

- Clear labels for each output.
- Original text, encrypted text, and decrypted text all clearly visible.
- No clutter or unnecessary information.
