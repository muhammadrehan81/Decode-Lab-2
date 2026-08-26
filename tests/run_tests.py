"""Automated test suite for Project 2 — Caesar cipher implementation.

Tests based on tests/TEST_CASES.md. Each test maps to requirement IDs.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from cipher import encrypt, decrypt

passed = 0
failed = 0
results = []


def check(test_id: str, requirement: str, description: str, actual: str, expected: str) -> None:
    global passed, failed
    status = "PASS" if actual == expected else "FAIL"
    if status == "PASS":
        passed += 1
    else:
        failed += 1
    results.append((test_id, requirement, status, description, expected, actual))


# --- TC-04: Basic Word Encryption ---
check("TC-04", "REQ-02", "Basic word encryption",
      encrypt("HELLO", 3), "KHOOR")

# --- TC-05: Sentence Encryption ---
check("TC-05", "REQ-02", "Sentence encryption",
      encrypt("HELLO WORLD", 3), "KHOOR ZRUOG")

# --- TC-06: Lowercase Encryption ---
check("TC-06", "REQ-02", "Lowercase encryption",
      encrypt("hello", 3), "khoor")

# --- TC-07: Mixed Case Encryption ---
check("TC-07", "REQ-02", "Mixed case encryption",
      encrypt("Hello World", 3), "Khoor Zruog")

# --- TC-08: Numbers and Punctuation Preserved ---
check("TC-08", "REQ-02", "Numbers and punctuation preserved",
      encrypt("Hello, World! 123", 3), "Khoor, Zruog! 123")

# --- TC-09: Basic Decryption ---
check("TC-09", "REQ-03", "Basic decryption",
      decrypt("KHOOR", 3), "HELLO")

# --- TC-10: Sentence Decryption ---
check("TC-10", "REQ-03", "Sentence decryption",
      decrypt("KHOOR ZRUOG", 3), "HELLO WORLD")

# --- TC-11: Lowercase Decryption ---
check("TC-11", "REQ-03", "Lowercase decryption",
      decrypt("khoor", 3), "hello")

# --- TC-12: Mixed Case Decryption ---
check("TC-12", "REQ-03", "Mixed case decryption",
      decrypt("Khoor Zruog", 3), "Hello World")

# --- TC-15: Round-Trip Basic ---
rt1 = decrypt(encrypt("HELLO", 3), 3)
check("TC-15", "REQ-06", "Round-trip basic",
      rt1, "HELLO")

# --- TC-16: Round-Trip Sentence ---
rt2 = decrypt(encrypt("Hello World", 3), 3)
check("TC-16", "REQ-06", "Round-trip sentence",
      rt2, "Hello World")

# --- TC-17: Round-Trip with Special Characters ---
rt3 = decrypt(encrypt("Hello, World! 123", 3), 3)
check("TC-17", "REQ-06", "Round-trip with special characters",
      rt3, "Hello, World! 123")

# --- TC-18: Single Character ---
enc_single = encrypt("A", 1)
dec_single = decrypt(enc_single, 1)
check("TC-18", "REQ-02, REQ-03", "Single character encrypt",
      enc_single, "B")
check("TC-18", "REQ-02, REQ-03", "Single character decrypt",
      dec_single, "A")

# --- TC-19: All Uppercase ---
check("TC-19", "REQ-02, REQ-03", "All uppercase with shift 1",
      encrypt("ABCDEFGHIJKLMNOPQRSTUVWXYZ", 1),
      "BCDEFGHIJKLMNOPQRSTUVWXYZA")

# --- TC-20: All Lowercase ---
check("TC-20", "REQ-02, REQ-03", "All lowercase with shift 1",
      encrypt("abcdefghijklmnopqrstuvwxyz", 1),
      "bcdefghijklmnopqrstuvwxyza")

# --- TC-21: No Letters Only Numbers and Punctuation ---
check("TC-21", "REQ-02, REQ-03", "Numbers and punctuation only",
      encrypt("12345!@#$%", 3), "12345!@#$%")

# --- TC-22: Shift of 0 ---
check("TC-22", "REQ-02", "Shift of 0",
      encrypt("Hello", 0), "Hello")

# --- TC-23: Shift of 13 (ROT13) ---
check("TC-23", "REQ-02", "Shift of 13 (ROT13)",
      encrypt("Hello", 13), "Uryyb")

# --- TC-24: Shift of 25 ---
check("TC-24", "REQ-02", "Shift of 25",
      encrypt("Hello", 25), "Gdkkn")

# --- TC-03: Empty Input Handling ---
check("TC-03", "REQ-01", "Empty input encryption",
      encrypt("", 3), "")
check("TC-03", "REQ-01", "Empty input decryption",
      decrypt("", 3), "")


# --- Summary ---
print("=" * 70)
print("TEST RESULTS — Project 2 Caesar Cipher Implementation")
print("=" * 70)
print(f"{'Test ID':<10} {'Req':<18} {'Status':<8} {'Description'}")
print("-" * 70)
for tid, req, status, desc, expected, actual in results:
    marker = "  " if status == "PASS" else " X"
    print(f"{tid:<10} {req:<18} {marker} {status:<6} {desc}")
print("-" * 70)
print(f"Total: {passed + failed} | Passed: {passed} | Failed: {failed}")
print("=" * 70)

sys.exit(0 if failed == 0 else 1)
