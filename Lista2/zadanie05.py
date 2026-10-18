"""Zadanie 5: osobne klucze do szyfrowania IV i odporność na distinguisher."""
from hashlib import md5
from secrets import token_bytes
from Crypto.Cipher import AES

BLOCK = 16


def encrypted_iv_cbc(key: bytes, iv_key: bytes, plaintext: bytes, iv: bytes) -> bytes:
    mask = AES.new(iv_key, AES.MODE_ECB).encrypt(iv)
    aes = AES.new(key, AES.MODE_ECB)
    previous = mask
    result = b""
    for i in range(0, len(plaintext), BLOCK):
        previous = aes.encrypt(bytes(a ^ b for a, b in zip(plaintext[i : i + BLOCK], previous)))
        result += previous
    return result


def main() -> None:
    key = token_bytes(BLOCK)
    iv = token_bytes(BLOCK)
    variants = {"independent": token_bytes(BLOCK), "ESSIV-MD5": md5(key).digest(), "complement": bytes(value ^ 0xFF for value in key)}
    for name, iv_key in variants.items():
        first = encrypted_iv_cbc(key, iv_key, bytes(BLOCK * 2), iv)
        second = encrypted_iv_cbc(key, iv_key, bytes(BLOCK), first[:BLOCK])
        print(f"{name}: distinguisher succeeds = {second == first[BLOCK:]}")


if __name__ == "__main__":
    main()