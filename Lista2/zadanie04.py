"""Zadanie 4: distinguisher AES-CBC-plain versus zapamietywana permutacja."""
from Crypto.Cipher import AES

BLOCK = 16


def cbc(key: bytes, plaintext: bytes, iv: bytes) -> bytes:
    aes = AES.new(key, AES.MODE_ECB)
    previous = iv
    result = b""
    for i in range(0, len(plaintext), BLOCK):
        previous = aes.encrypt(bytes(a ^ b for a, b in zip(plaintext[i : i + BLOCK], previous)))
        result += previous
    return result


def main() -> None:
    key = bytes.fromhex("00112233445566778899aabbccddeeff")
    zero = bytes(BLOCK)
    first = cbc(key, zero * 2, zero)
    second = cbc(key, zero, first[:BLOCK])
    print("c1:", first[:BLOCK].hex())
    print("c2:", first[BLOCK:].hex())
    print("c'1:", second.hex())
    print("CBC detected:", second == first[BLOCK:])


if __name__ == "__main__":
    main()