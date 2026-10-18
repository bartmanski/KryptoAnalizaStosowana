"""Zadanie 8: watermarking przy kolejnych, przewidywalnych IV."""
from Crypto.Cipher import AES

BLOCK = 16


def encrypt(key: bytes, iv_number: int, plaintext: bytes) -> bytes:
    return AES.new(key, AES.MODE_CBC, iv_number.to_bytes(BLOCK, "big")).encrypt(plaintext)


def main() -> None:
    key = bytes.fromhex("00112233445566778899aabbccddeeff")
    n = 100
    zero = bytes(BLOCK)
    one = (1).to_bytes(BLOCK, "big")
    c1 = encrypt(key, n, zero)
    c2 = encrypt(key, n + 1, one)
    print("N even: C1 == C2:", c1 == c2)
    print("For odd N swap the probe plaintexts; random collision probability is 2^-128.")


if __name__ == "__main__":
    main()