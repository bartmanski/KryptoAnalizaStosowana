"""Zadanie 12: odczyt ukrytej wiadomosci z zad12.txt."""
from pathlib import Path


def hidden_whitespace(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    bits = []
    for line in text.splitlines():
        if line.endswith(" "):
            bits.append("1")
        else:
            bits.append("0")
    values = [int("".join(bits[i : i + 8]), 2) for i in range(0, len(bits) - 7, 8)]
    return bytes(values).decode("utf-8", errors="replace")


if __name__ == "__main__":
    path = Path("zad12.txt")
    print(hidden_whitespace(path) if path.exists() else "Missing attachment: zad12.txt")