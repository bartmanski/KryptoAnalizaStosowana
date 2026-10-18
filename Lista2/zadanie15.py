"""Zadanie 15: two-time pad, CTR malleability oraz obrazy.

Wymaga: pycryptodome i Pillow. Oczekuje obraz1.png i obraz2.png.
"""
from pathlib import Path
from Crypto.Cipher import AES
from PIL import Image

BLOCK = 16


def read_raw(path: Path) -> tuple[bytes, int, int]:
    image = Image.open(path).convert("RGBA")
    return image.tobytes(), image.width, image.height


def save_bytes_as_image(data: bytes, width: int, height: int, path: str) -> None:
    Image.frombytes("RGBA", (width, height), data[: width * height * 4]).save(path)


def main() -> None:
    first, width, height = read_raw(Path("obraz1.png"))
    second, width2, height2 = read_raw(Path("obraz2.png"))
    if (width, height) != (width2, height2):
        raise ValueError("images must have the same dimensions")
    key = bytes.fromhex("00112233445566778899aabbccddeeff")
    c1 = AES.new(key, AES.MODE_CTR, nonce=b"", initial_value=0).encrypt(first)
    c2 = AES.new(key, AES.MODE_CTR, nonce=b"", initial_value=0).encrypt(second)
    xor_image = bytes(a ^ b for a, b in zip(c1, c2))
    save_bytes_as_image(xor_image, width, height, "xor.png")
    target = b"I hate you!" + second[len(b"I hate you!") :]
    modified = bytes(a ^ b ^ c for a, b, c in zip(c2, second, target))
    recovered = AES.new(key, AES.MODE_CTR, nonce=b"", initial_value=0).decrypt(modified)
    save_bytes_as_image(recovered, width, height, "modified.png")
    ecb = AES.new(key, AES.MODE_ECB).encrypt(first)
    cbc = AES.new(key, AES.MODE_CBC, bytes(BLOCK)).encrypt(first)
    save_bytes_as_image(ecb, width, height, "ecb.png")
    save_bytes_as_image(cbc, width, height, "cbc.png")
    print("Wrote xor.png, modified.png, ecb.png and cbc.png.")


if __name__ == "__main__":
    main()