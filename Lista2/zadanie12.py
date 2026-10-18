"""Zadanie 12: dlaczego CRC nie zapewnia uwierzytelnienia."""
import zlib
from hashlib import sha256


def main() -> None:
    secret = (123456789).to_bytes(8, "big")
    print("CRC(secret):", hex(zlib.crc32(secret)))
    print("SHA-256(secret):", sha256(secret).hexdigest())
    print("64-bit key: only 2^64 possibilities, so it is brute-forceable for high-value secrets.")
    print("CRC is linear and unkeyed; SHA-256 is collision-resistant but also unkeyed.")
    print("Use AEAD or a MAC instead of encrypting a value together with CRC.")


if __name__ == "__main__":
    main()