"""Przykładowy atak, gdy jeden z czynników RSA jest mały."""

from math import isqrt


def find_small_factor(n: int, limit: int) -> tuple[int, int]:
    """Search for a factor when p (or q) is known to be small."""
    if n % 2 == 0:
        return 2, n // 2
    for divisor in range(3, min(limit, isqrt(n)) + 1, 2):
        if n % divisor == 0:
            return divisor, n // divisor
    raise ValueError("Nie znaleziono małego czynnika w podanym limicie.")


def recover_private_exponent(n: int, e: int, small_factor_limit: int) -> int:
    p, q = find_small_factor(n, small_factor_limit)
    return pow(e, -1, (p - 1) * (q - 1))


if __name__ == "__main__":
    print("Użycie: d = recover_private_exponent(n, e, limit)")
    print("Atak działa, gdy jeden z czynników można przeszukać w rozsądnym limicie.")
