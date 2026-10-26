"""Zadanie 8: opis ataku SHA-1 chosen-prefix i PGP Web of Trust."""
if __name__ == "__main__":
    print("SHA-1 is Shambles used a chosen-prefix collision to create two related certificates.")
    print("In OpenPGP, a collision can make a malicious certification packet share a digest context with a valid one.")
    print("Modern systems should reject SHA-1 signatures and verify full fingerprints and algorithms.")
    print("Forging a real key requires the original research tooling and is intentionally not run here.")