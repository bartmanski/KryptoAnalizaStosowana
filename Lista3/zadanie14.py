"""Zadanie 14: XOR cancellation in iterated SHA-256 outputs."""
import hashlib


def digest(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def xor3(left: bytes, middle: bytes, right: bytes) -> bytes:
    return bytes(a ^ b ^ c for a, b, c in zip(left, middle, right))


if __name__ == "__main__":
    values = [b"FOO", b"BAR", b"FOOBAR"]
    result = xor3(*(digest(digest(value)) for value in values))
    print(result.hex())
    print("The exercise uses selected four-byte suffixes to control part of the second SHA-256 outputs.")
    print("This is a constrained brute-force phenomenon, not a break of all SHA-256 output bits.")