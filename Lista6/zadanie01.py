

from fractions import Fraction
from math import ceil, floor
from typing import Callable

from Crypto.PublicKey import RSA


Oracle = Callable[[int], bool]
Interval = tuple[Fraction, Fraction]


def _integer_count(intervals: list[Interval]) -> int:
    """Liczba liczb całkowitych w półotwartych przedziałach."""
    return sum(max(0, ceil(right) - ceil(left)) for left, right in intervals)


def rsa_encrypt(message: int, e: int, n: int) -> int:
    return pow(message, e, n)


def parity_oracle_attack(n: int, e: int, ciphertext: int, oracle: Oracle) -> int:
    """Odzyskaj m, gdy oracle(c) mówi, czy RSA-Decrypt(c) jest parzyste."""
    low, high = Fraction(0), Fraction(n)
    multiplier = pow(2, e, n)
    query = ciphertext

    for iteration in range(n.bit_length() + 1):
        query = query * multiplier % n
        if oracle(query):
            high = (low + high) / 2
        else:
            low = (low + high) / 2
        print(
            f"[parity {iteration + 1:4d}] "
            f"przedział kandydatów: [{ceil(low)}, {floor(high)}], "
            f"wartości: {_integer_count([(low, high)])}"
        )

    candidate = ceil(low)
    if candidate >= n or pow(candidate, e, n) != ciphertext:
        raise RuntimeError("Wyrocznia parity nie pozwoliła jednoznacznie odzyskać wiadomości.")
    return candidate


def _intersect(left: Fraction, right: Fraction, lower: Fraction, upper: Fraction) -> Interval | None:
    new_left = max(left, lower)
    new_right = min(right, upper)
    return (new_left, new_right) if new_left < new_right else None


def _merge_intervals(intervals: list[Interval]) -> list[Interval]:
    merged: list[Interval] = []
    for left, right in sorted(intervals):
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], right))
        else:
            merged.append((left, right))
    return merged


def _half_step(
    intervals: list[Interval], n: int, multiplier: int, is_lower_half: bool
) -> list[Interval]:
    """Przefiltruj możliwe m po odpowiedzi wyroczni half."""
    result: list[Interval] = []
    half = Fraction(n, 2)

    for left, right in intervals:
        first_k = floor(Fraction(multiplier * left, n))
        last_k = floor(Fraction(multiplier * right, n)) + 1
        for k in range(first_k, last_k + 1):
            base = Fraction(k * n, multiplier)
            if is_lower_half:
                interval = _intersect(left, right, base, base + half / multiplier)
            else:
                interval = _intersect(
                    left, right, base + half / multiplier, base + Fraction(n, multiplier)
                )
            if interval is not None:
                result.append(interval)
    return _merge_intervals(result)


def half_oracle_attack(n: int, e: int, ciphertext: int, oracle: Oracle) -> int:
    half = Fraction(n, 2)
    if oracle(ciphertext):
        intervals: list[Interval] = [(Fraction(0), half)]
    else:
        intervals = [(half, Fraction(n))]
    multiplier = 1

    for iteration in range(n.bit_length()):
        multiplier *= 2
        query = ciphertext * pow(multiplier, e, n) % n
        intervals = _half_step(intervals, n, multiplier, oracle(query))
        if not intervals:
            raise RuntimeError("Niespójna odpowiedź wyroczni half.")
        """
        print(
            f"[half   {iteration + 1:4d}] "
            f"przedziały: {len(intervals)}, "
            f"zakres obwiedni: [{ceil(intervals[0][0])}, "
            f"{floor(intervals[-1][1])}], "
            f"wartości łącznie: {_integer_count(intervals)}"
        )"""

        candidates = {
            ceil(left)
            for left, right in intervals
            if ceil(left) < right and ceil(left) < n
        }
        candidates = {
            candidate
            for candidate in candidates
            if pow(candidate, e, n) == ciphertext
        }
        if len(candidates) == 1:
            return candidates.pop()

    raise RuntimeError("Wyrocznia half nie pozwoliła jednoznacznie odzyskać wiadomości.")


def demonstrate() -> None:
    key = RSA.generate(1024)
    message_bytes = b"RSA oracle attack - 1024 bit demonstration"
    message = int.from_bytes(message_bytes, "big")
    ciphertext = rsa_encrypt(message, key.e, key.n)

    parity_queries = 0

    def parity_oracle(cipher: int) -> bool:
        nonlocal parity_queries
        parity_queries += 1
        return pow(cipher, key.d, key.n) % 2 == 0

    half_queries = 0

    def half_oracle(cipher: int) -> bool:
        nonlocal half_queries
        half_queries += 1
        return 2 * pow(cipher, key.d, key.n) < key.n

    recovered_by_parity = parity_oracle_attack(key.n, key.e, ciphertext, parity_oracle)
    recovered_by_half = half_oracle_attack(key.n, key.e, ciphertext, half_oracle)

    assert recovered_by_parity == message
    assert recovered_by_half == message
    print(f"Długość klucza: {key.n.bit_length()} bitów")
    print(f"Oryginał: {message_bytes!r}")
    print(f"Parity: {recovered_by_parity.to_bytes(len(message_bytes), 'big')!r}")
    print(f"Half:   {recovered_by_half.to_bytes(len(message_bytes), 'big')!r}")
    print(f"Zapytania parity: {parity_queries}")
    print(f"Zapytania half:   {half_queries}")


if __name__ == "__main__":
    demonstrate()
