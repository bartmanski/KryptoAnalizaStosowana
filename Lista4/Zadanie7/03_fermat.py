"""Faktoryzacja Fermata dla modułu z bliskimi czynnikami."""

from math import isqrt


def fermat_factor(n: int) -> tuple[int, int]:
    """Return p, q when |p-q| is small."""
    x = isqrt(n)
    if x * x < n:
        x += 1
    while True:
        square = x * x - n
        y = isqrt(square)
        if y * y == square:
            return x - y, x + y
        x += 1


def decrypt_with_fermat(n: int, e: int, c: int) -> bytes:
    p, q = fermat_factor(n)
    d = pow(e, -1, (p - 1) * (q - 1))
    message = pow(c, d, n)
    return message.to_bytes((message.bit_length() + 7) // 8, "big")


if __name__ == "__main__":
    print("Fermat startuje od ceil(sqrt(n)) i szuka x^2-n = y^2.")
    print("Najlepszy przypadek to p i q bardzo bliskie sobie.")
