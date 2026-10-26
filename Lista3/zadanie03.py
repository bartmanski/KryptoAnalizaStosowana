"""Zadanie 3: kolizja między dwoma rozłącznymi zbiorami."""
import hashlib


def digest_prefix(value: str, bits: int) -> int:
    digest = hashlib.sha256(value.encode()).digest()
    return int.from_bytes(digest, "big") >> (256 - bits)


def disjoint_search(bits: int, limit: int = 1_000_000):
    boys: dict[int, str] = {}
    for number in range(limit):
        boys.setdefault(digest_prefix(f"boy-{number}", bits), f"boy-{number}")
    for number in range(limit):
        value = f"girl-{number}"
        prefix = digest_prefix(value, bits)
        if prefix in boys:
            return boys[prefix], value, prefix
    return None


if __name__ == "__main__":
    print(disjoint_search(32, 200_000))