"""Zadanie 11: szyfr blokowy jako losowa permutacja bajtow."""
import math
import secrets


def make_key(size: int) -> list[int]:
    key = list(range(size))
    secrets.SystemRandom().shuffle(key)
    return key


def encrypt_ecb(data: bytes, key: list[int]) -> bytes:
    return bytes(key[value] for value in data)


def decrypt_ecb(data: bytes, key: list[int]) -> bytes:
    inverse = [0] * len(key)
    for source, target in enumerate(key):
        inverse[target] = source
    return bytes(inverse[value] for value in data)


def main() -> None:
    key = make_key(256)
    data = b"CBC, CFB, OFB and CTR have different behavior." * 4
    encrypted = encrypt_ecb(data, key)
    assert decrypt_ecb(encrypted, key) == data
    print("ECB round trip:", len(data), "bytes")
    for bits in (8, 16, 32, 64, 128):
        approximation = bits * 2**bits - 2**bits / math.log(2)
        print(f"{bits}-bit block: log2((2^{bits})!) ~= {approximation:.3e}")


if __name__ == "__main__":
    main()