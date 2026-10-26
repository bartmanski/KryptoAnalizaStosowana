"""Zadanie 11: ukrywanie hasha w opcjonalnych spacjach na koncach linii."""
import hashlib
from pathlib import Path


def mine_trailing_spaces(lines: list[str], zeroes: int, limit: int = 1_000_000):
    for counter in range(limit):
        candidate = lines[:]
        candidate[counter % len(candidate)] = candidate[counter % len(candidate)].rstrip(" ") + " " * (counter % 4)
        data = ("\n".join(candidate) + "\n").encode()
        digest = hashlib.sha256(data).hexdigest()
        if digest.startswith("0" * zeroes):
            return data, digest
    return None


if __name__ == "__main__":
    result = mine_trailing_spaces(["Line one", "Line two", "Line three"], 4, 100_000)
    print(result[1] if result else "not found in the trial limit")