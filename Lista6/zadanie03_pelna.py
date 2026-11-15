"""Atak Bleichenbachera z pełną wyrocznią PKCS#1 v1.5 dla Zadania 3."""

from pathlib import Path
from time import perf_counter

from zadanie02 import (
    bleichenbacher_attack,
    full_pkcs1_oracle,
    load_challenge,
    remove_pkcs1_padding,
)


def main() -> None:
    archive_path = Path(__file__).with_name("padding.tar.xz")
    output_path = Path(__file__).with_name("zadanie03_pelna_wynik.txt")
    key, ciphertext = load_challenge(archive_path, challenge=2)

    started = perf_counter()
    recovered, query_count = bleichenbacher_attack(
        key, ciphertext, lambda candidate: full_pkcs1_oracle(candidate, key)
    )
    elapsed = perf_counter() - started
    encoded = recovered.to_bytes(key.key_bytes, "big")
    message = remove_pkcs1_padding(encoded)
    result = (
        f"Długość klucza: {key.key_bits} bitów\n"
        f"Odzyskana wiadomość: {message!r}\n"
        f"Liczba zapytań do wyroczni: {query_count}\n"
        f"Czas ataku: {elapsed:.3f} s\n"
    )
    output_path.write_text(result, encoding="utf-8")
    print(result, end="")
    print(f"Wynik zapisano w: {output_path}")


if __name__ == "__main__":
    main()
