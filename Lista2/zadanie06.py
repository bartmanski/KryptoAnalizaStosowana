"""Zadanie 6: prawdopodobienstwo kolizji blokow."""
import math


def collision_probability(samples: int, bits: int) -> float:
    return -math.expm1(-samples * (samples - 1) / (2 * 2**bits))


def main() -> None:
    for block_size in (8, 16):
        print(f"{block_size}-byte blocks")
        for label, size in (("1 MB", 2**20), ("1 GB", 2**30), ("1 TB", 2**40)):
            print(label, collision_probability(size // block_size, block_size * 8))
    print("The same formula applies independently to each 1 MB fragment after reseeding.")


if __name__ == "__main__":
    main()