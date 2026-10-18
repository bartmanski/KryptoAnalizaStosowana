"""Zadanie 1: AES-CBC-plain z niestandardowym paddingiem zerowym."""
from Crypto.Cipher import AES

BLOCK = 16


def xor_bytes(left: bytes, right: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(left, right))


def decrypt_zero_padded(ciphertext: bytes, key: bytes, iv: bytes) -> bytes:
    if len(ciphertext) == 0 or len(ciphertext) % BLOCK or len(iv) != BLOCK:
        raise ValueError("ciphertext and IV must contain complete AES blocks")
    aes = AES.new(key, AES.MODE_ECB)
    previous = iv
    plaintext = bytearray()
    for offset in range(0, len(ciphertext), BLOCK):
        block = ciphertext[offset : offset + BLOCK]
        plaintext.extend(xor_bytes(aes.decrypt(block), previous))
        previous = block
    return bytes(plaintext).rstrip(b"\x00")


def main() -> None:
    ciphertext = bytes.fromhex(
        "92c22adb79a046e2b6bef99777389516"
        "b48b0a12cea30f4ed3dd7f2ece74fc78"
        "5df3eab6dfe5399d2ea0731d2b812234"
        "1e1aadaf53242a650416628fafc99bf2"
        "4f8313e6833a4678345cb201bc0cff20"
        "24c12a7a70d394c952a9cf6ed5ffb2f7"
        "9cc066ccae0d107d531629f381de5f84"
        "2d1605ffd2b8a17223fb29ca1d62a023"
        "813968a86b32ca465ede499c5d302e30"
        "99ec08e27d1f0711e3ebd1fdfd093e83"
        "98538101e4e3ac15eafa144c484d60d2"
    )
    key = bytes.fromhex("7dfa554b1b7f08bb6cdfa868594d47bf")
    iv = bytes.fromhex("103f182962a783d5b847de76e20ef159")
    print(decrypt_zero_padded(ciphertext, key, iv).decode("utf-8"))


if __name__ == "__main__":
    main()