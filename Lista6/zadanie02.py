"""Uproszczony atak Bleichenbachera na RSA PKCS#1 v1.5."""

from dataclasses import dataclass
from math import ceil
from pathlib import Path
import tarfile
from time import perf_counter
from typing import Callable


Oracle = Callable[[int], bool]
Interval = tuple[int, int]


@dataclass(frozen=True)
class RSAKey:
    key_bits: int
    key_bytes: int
    n: int
    e: int
    d: int


def ceil_div(left: int, right: int) -> int:
    return -(-left // right)


def load_challenge(archive_path: Path, challenge: int = 1) -> tuple[RSAKey, int]:
    """Wczytaj klucz prywatny i szyfrogram z padding.tar.xz."""
    prefix = f"padding/bleichenbacher/"
    with tarfile.open(archive_path) as archive:
        key_lines = archive.extractfile(f"{prefix}RSAkey{challenge}").readlines()
        ciphertext = int(
            archive.extractfile(f"{prefix}cipher{challenge}.txt")
            .readline()
            .strip()
        )

    values = [int(line) for line in key_lines]
    return RSAKey(values[0], values[1], values[2], values[3], values[6]), ciphertext


def remove_pkcs1_padding(encoded_message: bytes) -> bytes:
    """Usuń blok 00 02 PS 00 i zwróć dane aplikacyjne."""
    if not encoded_message.startswith(b"\x00\x02"):
        raise ValueError("Odzyskany blok nie ma prefiksu PKCS#1 v1.5.")
    separator = encoded_message.find(b"\x00", 2)
    if separator < 10:
        raise ValueError("Sekcja paddingu PKCS#1 v1.5 jest za krótka.")
    return encoded_message[separator + 1 :]


def full_pkcs1_oracle(candidate: int, key: RSAKey) -> bool:
    """Prawdziwa wyrocznia poprawności paddingu PKCS#1 v1.5."""
    encoded = pow(candidate, key.d, key.n).to_bytes(key.key_bytes, "big")
    if len(encoded) < 11 or encoded[:2] != b"\x00\x02":
        return False
    separator = encoded.find(b"\x00", 2)
    if separator < 10:
        return False
    return all(byte != 0 for byte in encoded[2:separator]) and separator + 1 < len(encoded)


def bleichenbacher_attack(
    key: RSAKey, ciphertext: int, oracle: Oracle
) -> tuple[int, int]:
    n, e = key.n, key.e
    block_size = key.key_bytes
    B = 1 << (8 * (block_size - 2))
    lower, upper = 2 * B, 3 * B - 1
    query_count = 0

    def ask(s: int) -> bool:
        nonlocal query_count
        query_count += 1
        return oracle(ciphertext * pow(s, e, n) % n)

    def find_s(
        start: int, phase: str, end: int | None = None
    ) -> int | None:
        started = perf_counter()
        attempts = 0
        candidate = start
        while end is None or candidate <= end:
            attempts += 1
            if ask(candidate):
                elapsed = perf_counter() - started
                print(
                    f"[{phase}] znaleziono s={candidate}; "
                    f"prób: {attempts}; czas: {elapsed:.3f} s"
                )
                return candidate
            candidate += 1
        elapsed = perf_counter() - started
        print(
            f"[{phase}] brak s w zakresie od {start}; "
            f"prób: {attempts}; czas: {elapsed:.3f} s"
        )
        return None

    # Faza 1: s1 >= ceil((n + 2B)/(3B - 1)).
    s = find_s(ceil_div(n + lower, upper), "faza 1")
    if s is None:
        raise RuntimeError("Nie znaleziono pierwszego s.")

    intervals: list[Interval] = [(lower, upper)]
    while True:
        updated: list[Interval] = []
        for left, right in intervals:
            first_r = ceil_div(left * s - upper, n)
            last_r = (right * s - lower) // n
            for r in range(first_r, last_r + 1):
                new_left = max(left, ceil_div(lower + r * n, s))
                new_right = min(right, (upper + r * n) // s)
                if new_left <= new_right:
                    updated.append((new_left, new_right))

        intervals = _merge_intervals(updated)
        if len(intervals) == 1 and intervals[0][0] == intervals[0][1]:
            return intervals[0][0], query_count

        if len(intervals) > 1:
            # Faza 2: przy wielu przedziałach sprawdzamy kolejne s.
            next_s = find_s(s + 1, "faza 2")
            if next_s is None:
                raise RuntimeError("Nie znaleziono kolejnego s.")
            s = next_s
        else:
            # Faza 3: dla jednego przedziału wybieramy kolejne r i
            # przeszukujemy przedział s wynikający z nierówności.
            left, right = intervals[0]
            r = max(1, ceil_div(2 * s * right - lower, n))
            while True:
                start = ceil_div(lower + r * n, right)
                end = (upper + r * n) // left
                next_s = find_s(start, "faza 3", end)
                if next_s is not None:
                    s = next_s
                    break
                r += 1


def _merge_intervals(intervals: list[Interval]) -> list[Interval]:
    merged: list[Interval] = []
    for left, right in sorted(intervals):
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], right))
        else:
            merged.append((left, right))
    return merged


def demonstrate() -> None:
    archive_path = Path(__file__).with_name("padding.tar.xz")
    key, ciphertext = load_challenge(archive_path)
    B = 1 << (8 * (key.key_bytes - 2))

    def oracle(candidate: int) -> bool:
        plaintext = pow(candidate, key.d, key.n)
        return 2 * B <= plaintext <= 3 * B - 1

    recovered, query_count = bleichenbacher_attack(key, ciphertext, oracle)
    encoded = recovered.to_bytes(key.key_bytes, "big")
    message = remove_pkcs1_padding(encoded)

    print(f"Długość klucza: {key.key_bits} bitów")
    print(f"Odzyskany blok: {encoded.hex()}")
    print(f"Odzyskana wiadomość: {message!r}")
    print(f"Liczba zapytań do wyroczni: {query_count}")


if __name__ == "__main__":
    demonstrate()
