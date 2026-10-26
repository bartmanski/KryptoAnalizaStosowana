"""Zadanie 9: CRC32 preimage suffix and collision demonstrations."""
import zlib


def known_suffix_demo() -> None:
    message = b"This is a very important message."
    suffix = b"\xca\xc8\x98\x8c"
    print(f"{zlib.crc32(message + suffix):08X}")


def crc32_suffix(message: bytes, target: int) -> bytes:
    """Find a four-byte suffix by exhaustive search (educational, not optimized)."""
    for value in range(2**32):
        suffix = value.to_bytes(4, "big")
        if zlib.crc32(message + suffix) == target:
            return suffix
    raise RuntimeError("suffix not found")


if __name__ == "__main__":
    known_suffix_demo()
    print("CRC32 is linear and has only 32 bits; fast algebraic reverse implementations are possible.")