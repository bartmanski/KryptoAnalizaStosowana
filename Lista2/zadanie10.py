"""Zadanie 10: jednolita permutacja z losowych bitow."""
import secrets


def uniform_below(limit: int) -> int:
    bits = max(1, (limit - 1).bit_length())
    while True:
        value = secrets.randbits(bits)
        if value < limit:
            return value


def random_permutation(size: int) -> list[int]:
    result = list(range(size))
    for index in range(size - 1, 0, -1):
        chosen = uniform_below(index + 1)
        result[index], result[chosen] = result[chosen], result[index]
    return result


if __name__ == "__main__":
    permutation = random_permutation(10)
    print(permutation)
    assert sorted(permutation) == list(range(10))