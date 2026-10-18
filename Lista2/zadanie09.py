"""Zadanie 9: plastycznosc CBC - modyfikacja nieparzystych blokow."""
from Crypto.Cipher import AES

BLOCK = 16


def main() -> None:
    key = bytes.fromhex("00112233445566778899aabbccddeeff")
    iv = bytes(BLOCK)
    original = b"block-one-public" + b"pay-amount-10!!!" + b"trailing-block.."
    target = b"pay-amount-99!!!"
    ciphertext = AES.new(key, AES.MODE_CBC, iv).encrypt(original)
    modified = bytearray(ciphertext)
    start = 0
    modified[start : start + BLOCK] = bytes(a ^ b ^ c for a, b, c in zip(modified[start : start + BLOCK], original[BLOCK : 2 * BLOCK], target))
    result = AES.new(key, AES.MODE_CBC, iv).decrypt(bytes(modified))
    print("corrupted block 1:", result[:BLOCK].hex())
    print("controlled block 2:", result[BLOCK : 2 * BLOCK].decode())


if __name__ == "__main__":
    main()