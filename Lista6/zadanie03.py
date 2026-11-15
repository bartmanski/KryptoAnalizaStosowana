"""Atak Bleichenbachera na 1024-bitowy szyfrogram z archiwum."""

from pathlib import Path
from time import perf_counter

from zadanie02 import (
    bleichenbacher_attack,
    load_challenge,
    remove_pkcs1_padding,
)


def main() -> None:
    archive_path = Path(__file__).with_name("padding.tar.xz")
    output_path = Path(__file__).with_name("zadanie03_wynik.txt")
    key, ciphertext = load_challenge(archive_path, challenge=2)
    B = 1 << (8 * (key.key_bytes - 2))

    def oracle(candidate: int) -> bool:
        plaintext = pow(candidate, key.d, key.n)
        return 2 * B <= plaintext <= 3 * B - 1

    started = perf_counter()
    recovered, query_count = bleichenbacher_attack(key, ciphertext, oracle)
    elapsed = perf_counter() - started
    encoded = recovered.to_bytes(key.key_bytes, "big")
    message = remove_pkcs1_padding(encoded)

    result = (
        f"Długość klucza: {key.key_bits} bitów\n"
        f"Odzyskany blok hex: {encoded.hex()}\n"
        f"Odzyskana wiadomość: {message!r}\n"
        f"Liczba zapytań do wyroczni: {query_count}\n"
        f"Czas ataku: {elapsed:.3f} s\n"
    )
    output_path.write_text(result, encoding="utf-8")
    print(result, end="")
    print(f"Wynik zapisano w: {output_path}")


if __name__ == "__main__":
    main()
