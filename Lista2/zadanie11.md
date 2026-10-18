# Zadanie 11

Klucz jest permutacją wszystkich wartości bloku. Dla bloku $b$-bitowego liczba kluczy wynosi $(2^b)!$, a entropia:

$$H=\log_2((2^b)!).$$

W ECB szyfrowanie jest podstawieniem bloków, więc powtarzające się bloki plaintextu dają powtarzające się szyfrogramy. W CBC zależy to od poprzedniego stanu, w CFB/OFB ważne jest ponowne użycie stanu, a w CTR ponowne użycie nonce prowadzi do two-time pad.

Uruchom: `python zadanie11.py`.