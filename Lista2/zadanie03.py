"""Zadanie 3: bit-flipping CBC oraz szyfrowanie IV przez AES."""
from Crypto.Cipher import AES
from secrets import token_bytes

BLOCK = 16


def xor_bytes(*parts: bytes) -> bytes:
    return bytes(parts[0][i] ^ parts[1][i] ^ parts[2][i] for i in range(len(parts[0])))


def cbc_encrypt(data: bytes, key: bytes, iv: bytes) -> bytes:
    aes = AES.new(key, AES.MODE_ECB)
    previous = iv
    result = b""
    for i in range(0, len(data), BLOCK):
        previous = aes.encrypt(xor_bytes(data[i : i + BLOCK], previous, bytes(BLOCK)))
        result += previous
    return result


def main() -> None:
    key = token_bytes(BLOCK)
    iv = token_bytes(BLOCK)
    original = b"Send $100 to Bob from my account."
    target = b"Send $100 to Eve from my account."
    original += b" " * ((-len(original)) % BLOCK)
    target += b" " * ((-len(target)) % BLOCK)
    ciphertext = cbc_encrypt(original, key, iv)
    modified_iv = xor_bytes(iv, original[:BLOCK], target[:BLOCK])
    modified = modified_iv + ciphertext
    decrypted = AES.new(key, AES.MODE_CBC, modified[:BLOCK]).decrypt(modified[BLOCK:])
    print(decrypted.decode())


if __name__ == "__main__":
    main()