"""Zadanie 13: model idei Nostradamus/herding attack."""
import hashlib


def commitment(message: bytes) -> bytes:
    return hashlib.sha256(message).digest()


if __name__ == "__main__":
    print("Nostradamus prepares many diamond states with collisions and commits to one final hash.")
    print("After seeing a prefix, the attacker chooses a bridge into the diamond and appends a meaningful suffix.")
    print("The same structure can target a hash prefix, but cost grows with the prefix width and security target.")
    print("Example commitment:", commitment(b"forecast").hex())