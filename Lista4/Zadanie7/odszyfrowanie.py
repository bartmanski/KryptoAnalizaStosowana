"""Odszyfrowanie szyfrogramów z modułu szyfrogramy.py."""

from math import gcd, isqrt

from szyfrogramy import SZYFROGRAMY


def integer_cube_root(value: int) -> int:
    low, high = 0, 1 << ((value.bit_length() + 2) // 3)
    while low + 1 < high:
        middle = (low + high) // 2
        if middle**3 <= value:
            low = middle
        else:
            high = middle
    return high if high**3 <= value else low


def decrypt_short_message(n: int, c: int, max_k: int = 100_000) -> bytes:
    """Recover m when m^3 = c + k*n for a small k."""
    for k in range(max_k):
        message = integer_cube_root(c + k * n)
        if message**3 == c + k * n:
            return message.to_bytes((message.bit_length() + 7) // 8, "big")
    raise ValueError(f"Nie znaleziono wiadomości dla k < {max_k}.")




def factor_small(n: int, limit: int = 20_000_000) -> tuple[int, int]:
    """Find a factor only in a bounded range."""
    for divisor in range(2, min(isqrt(n), limit) + 1):
        if n % divisor == 0:
            return divisor, n // divisor
    raise ValueError(f"Nie znaleziono czynnika mniejszego niż {limit}.")


def decrypt_with_factors(n: int, e: int, c: int) -> bytes:
    p, q = factor_small(n)
    phi = (p - 1) * (q - 1)
    if gcd(e, phi) != 1:
        raise ValueError(
            "e nie ma odwrotności modulo phi(n); ten zestaw parametrów "
            "nie definiuje standardowego RSA."
        )
    d = pow(e, -1, phi)
    message = pow(c, d, n)
    return message.to_bytes((message.bit_length() + 7) // 8, "big")


def decrypt_with_known_factors(
    n: int, e: int, c: int, factors: list[int]
) -> bytes:
    """Decrypt multi-prime RSA when all factors and a valid d are known."""
    if any(n % factor != 0 for factor in factors):
        raise ValueError("Podane czynniki nie dzielą n.")
    phi = 1
    for factor in factors:
        phi *= factor - 1
    if gcd(e, phi) != 1:
        raise ValueError(
            "e nie jest odwracalne modulo phi(n); potrzebne są "
            "pierwiastki modularne zamiast jednego wykładnika d."
        )
    d = pow(e, -1, phi)
    message = pow(c, d, n)
    return message.to_bytes((message.bit_length() + 7) // 8, "big")


def fermat_factor(n: int) -> tuple[int, int]:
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
    print("Szyfrogram 1:", decrypt_with_fermat(*SZYFROGRAMY[1]).decode("utf-8"))
    print("Szyfrogram 3:",decrypt_short_message(SZYFROGRAMY[3][0], SZYFROGRAMY[3][2]).decode("utf-8"))
    print("Szyfrogram 4:", decrypt_with_factors(*SZYFROGRAMY[4]).decode("utf-8"))
    print("Szyfrogram 5:", decrypt_with_factors(*SZYFROGRAMY[5]).decode("utf-8"))
    
    
