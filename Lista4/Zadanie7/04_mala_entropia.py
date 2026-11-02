"""Ataki na RSA bez paddingu, gdy wiadomość ma małą entropię."""


def integer_cube_root(value: int) -> int:
   low, high = 0, 1 << ((value.bit_length() + 2) // 3)
   while low + 1 < high:
       middle = (low + high) // 2
       if middle**3 <= value:
           low = middle
       else:
           high = middle
   return high if high**3 <= value else low


def broadcast_attack(ciphertexts: list[tuple[int, int]], e: int = 3) -> bytes:
   """Recover one plaintext encrypted under at least e coprime moduli."""
   if len(ciphertexts) < e:
       raise ValueError("Potrzeba co najmniej e szyfrogramów.")
   moduli = [item[0] for item in ciphertexts[:e]]
   residues = [item[1] for item in ciphertexts[:e]]
   product = 1
   for modulus in moduli:
       product *= modulus
   combined = 0
   for residue, modulus in zip(residues, moduli):
       partial = product // modulus
       combined += residue * partial * pow(partial, -1, modulus)
   combined %= product
   message = integer_cube_root(combined)
   if message**e != combined:
       raise ValueError("Szyfrogramy nie reprezentują tej samej wiadomości.")
   return message.to_bytes((message.bit_length() + 7) // 8, "big")


def recover_message(n: int, e: int, c: int, prefix: str, max_value: int) -> str:
    for value in range(max_value + 1):
        candidate = f"{prefix}{value}".encode("utf-8")
        message = int.from_bytes(candidate, "big")
        if pow(message, e, n) == c:
            return candidate.decode("utf-8")
    raise ValueError("Nie znaleziono wiadomości w zadanym zakresie.")


if __name__ == "__main__":
    print("Podaj n, e, c oraz znany prefiks i wywołaj recover_message.")
