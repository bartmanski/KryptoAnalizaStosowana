"""Atak na RSA z małym modułem: faktoryzacja przez dzielenie próbne."""

from math import isqrt


N = 188623968747499
E = 3
C = 109688584900477


def factor_by_trial_division(n: int) -> tuple[int, int]:
    """Find factors of a deliberately small RSA modulus."""
    if n % 2 == 0:
        return 2, n // 2
    divisor = 3
    while divisor <= isqrt(n):
        if n % divisor == 0:
            return divisor, n // divisor
        divisor += 2
    raise ValueError("Nie znaleziono nietrywialnego dzielnika.")


def decrypt_small_rsa(n: int, e: int, c: int) -> bytes:
    p, q = factor_by_trial_division(n)
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    message = pow(c, d, n)
    return message.to_bytes((message.bit_length() + 7) // 8, "big")


if __name__ == "__main__":
    p, q = factor_by_trial_division(N)
    print(f"p = {p}, q = {q}")
    print(decrypt_small_rsa(N, E, C).decode("utf-8"))
