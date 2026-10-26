"""Zadanie 7: analiza demonstracji SHAttered."""
import hashlib
from pathlib import Path


def sha1(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()


if __name__ == "__main__":
    print("SHAttered found a practical chosen-prefix-style collision for full SHA-1 PDFs.")
    for name in ("shattered-1.pdf", "shattered-2.pdf"):
        path = Path(name)
        if path.exists():
            print(name, sha1(path))
        else:
            print(name, "missing: download the official SHAttered pair first")