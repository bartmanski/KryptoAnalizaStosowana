"""Zadanie 7: rozklad dlugosci cyklu OFB i kolizje."""
import math


def birthday(samples: int, bits: int) -> float:
    return -math.expm1(-samples * (samples - 1) / (2 * 2**bits))


def main() -> None:
    print("E[k] = (2^n + 1) / 2")
    print("P(k < 2^64, n=128) ~= 2^-64")
    print("AES/OFB, 1 TB collision:", birthday(2**40 // 16, 128))
    print("AES/OFB, 25 MB collision:", birthday(25 * 2**20 // 16, 128))
    print("Blowfish/OFB, 1 TB collision:", birthday(2**40 // 8, 64))
    print("Blowfish/CTR: keep the birthday probability negligible; 2^32 blocks is a rough limit.")


if __name__ == "__main__":
    main()