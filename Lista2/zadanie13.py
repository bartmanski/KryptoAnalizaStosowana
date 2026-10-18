"""Zadanie 13: znacznik jawny szyfrowany versus hash klucza."""
from hashlib import sha256


def main() -> None:
    key = b"example key"
    known = b"MAGIC HEADER"
    encrypted_check = bytes(a ^ b for a, b in zip(known, key * 2))
    digest = sha256(b"random salt" + key).digest()
    print("Encrypted marker:", encrypted_check.hex())
    print("Salted key hash:", digest.hex())
    print("A 128-bit marker makes false acceptance about 2^-128, but neither method authenticates data.")


if __name__ == "__main__":
    main()