"""Zadanie 2: birthday collision search for HTML color values."""
import hashlib


def html(color: str, text: str = "Jest wspaniale!") -> bytes:
    return f"<p style='color: #{color}'>{text}</p>".encode()


def birthday_search(bits: int, target_pairs: int = 2_000_000):
    seen: dict[int, str] = {}
    for value in range(target_pairs):
        color = f"{value:06x}"
        digest = hashlib.sha256(html(color)).digest()
        prefix = int.from_bytes(digest, "big") >> (256 - bits)
        if prefix in seen:
            return seen[prefix], color, prefix
        seen[prefix] = color
    return None


if __name__ == "__main__":
    print(birthday_search(32))