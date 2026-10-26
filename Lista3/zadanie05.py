"""Zadanie 5: prawdopodobienstwo kolizji short ID kluczy."""
import math


def birthday_probability(items: int, bits: int) -> float:
    return 1 - math.exp(-items * (items - 1) / (2 * 2**bits))


if __name__ == "__main__":
    for count in (20, 50, 100, 1000):
        print(count, birthday_probability(count, 32))
    print("Evil32: attacker generates a key whose 32-bit short ID matches a trusted key.")
    print("Always compare the full fingerprint, not a short ID.")