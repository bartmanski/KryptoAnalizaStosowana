"""Zadanie 2: oracle paddingowy PKCS#7 i atak Vaudenaya."""
from Crypto.Cipher import AES
from secrets import token_bytes

BLOCK = 16


def pkcs7_pad(data: bytes) -> bytes:
    count = BLOCK - len(data) % BLOCK
    return data + bytes([count]) * count


def oracle(ciphertext: bytes, iv: bytes, key: bytes) -> bool:
    if len(ciphertext) == 0 or len(ciphertext) % BLOCK or len(iv) != BLOCK:
        return False
    plaintext = AES.new(key, AES.MODE_CBC, iv).decrypt(ciphertext)
    count = plaintext[-1]
    return 1 <= count <= BLOCK and plaintext[-count:] == bytes([count]) * count


def recover_block(previous: bytes, current: bytes, check) -> bytes:
    recovered = bytearray(BLOCK)
    crafted = bytearray(previous)
    for pad in range(1, BLOCK + 1):
        index = BLOCK - pad
        for position in range(index + 1, BLOCK):
            crafted[position] = previous[position] ^ recovered[position] ^ pad
        for guess in range(256):
            crafted[index] = guess
            if check(bytes(crafted), current):
                if pad == 1 and index > 0:
                    probe = bytearray(crafted)
                    probe[index - 1] ^= 1
                    if not check(bytes(probe), current):
                        continue
                recovered[index] = guess ^ previous[index] ^ pad
                break
        else:
            raise RuntimeError(f"no byte found at position {index}")
    return bytes(recovered)


def attack(ciphertext: bytes, iv: bytes, check) -> bytes:
    blocks = [iv] + [ciphertext[i : i + BLOCK] for i in range(0, len(ciphertext), BLOCK)]
    recovered = b""
    for index in range(1, len(blocks)):
        recovered += recover_block(blocks[index - 1], blocks[index], check)
    count = recovered[-1]
    if recovered[-count:] != bytes([count]) * count:
        raise ValueError("invalid recovered padding")
    return recovered[:-count]


def main() -> None:
    key = token_bytes(BLOCK)
    iv = token_bytes(BLOCK)
    message = b"Padding oracle attack demonstration."
    encrypted = AES.new(key, AES.MODE_CBC, iv).encrypt(pkcs7_pad(message))
    recovered = attack(encrypted, iv, lambda left, right: oracle(right, left, key))
    print("original:", message)
    print("recovered:", recovered)
    assert recovered == message


if __name__ == "__main__":
    main()