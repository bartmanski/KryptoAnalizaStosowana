"""Zadanie 14: ECB, maly blok Blowfish i CVE-2013-7252."""
from collections import Counter


def main() -> None:
    blocks = [b"samepass", b"samepass", b"different", b"different"]
    print("Repeated ECB blocks:", [item for item, count in Counter(blocks).items() if count > 1])
    print("Blowfish has a 64-bit block, so birthday collisions appear near 2^32 blocks.")
    print("CVE-2013-7252: include affected KWallet revision, vulnerable code path, impact and fix in the presentation.")


if __name__ == "__main__":
    main()