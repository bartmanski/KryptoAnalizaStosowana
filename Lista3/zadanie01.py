"""Zadanie 1: brute-force kolizji prefiksu SHA-256 w HTML."""
import hashlib


def document(class_name: str, text: str) -> bytes:
    return f"<p class=\"{class_name}\">{text}</p>".encode()


def find_collision(text_left: str, text_right: str, bits: int, limit: int = 10_000_000):
    mask = (1 << bits) - 1
    table: dict[int, str] = {}
    for number in range(limit):
        candidate = f"x{number:08x}"
        left = int.from_bytes(hashlib.sha256(document(candidate, text_left)).digest(), "big") >> (256 - bits)
        table.setdefault(left, candidate)
        right = int.from_bytes(hashlib.sha256(document(candidate, text_right)).digest(), "big") >> (256 - bits)
        if right in table and table[right] != candidate:
            return table[right], candidate, right & mask
    return None


if __name__ == "__main__":
    print(find_collision("Jest bombowo!", "Jest kiepsko!", 24, 200_000))