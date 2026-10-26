# Zadanie 9
# Zadanie 9 - dlaczego CRC32 nie jest bezpiecznym hashem

## CRC a hash kryptograficzny

CRC32 został zaprojektowany do wykrywania przypadkowych błędów transmisji. Ma 32 bity, więc istnieje tylko $2^{32}$ wyników. Co ważniejsze, CRC jest liniowe nad ciałem $GF(2)$: XOR wiadomości odpowiada XOR-owi ich wpływów na wynik, z uwzględnieniem stałego modelu inicjalizacji.

Z liniowości wynika, że zmiany w wiadomości można opisać układem równań liniowych. Wybieramy bity, które możemy zmienić, i rozwiązujemy układ tak, aby różnica CRC miała żądaną wartość. Nie trzeba testować wszystkich $2^{32}$ możliwości.

## Czterobajtowy sufiks

Jeżeli do dowolnej wiadomości dopiszemy dokładnie cztery bajty, te 32 bity dają 32 zmienne. Transformacja od sufiksu do końcowego CRC jest liniowa i dla standardowego CRC32 jest odwracalna. Możemy więc obliczyć sufiks prowadzący do dowolnego celu, np. `DEADBEEF`.

W zadaniu:

```python
msg = b"This is a very important message."
suffix = b"\xca\xc8\x98\x8c"
```

Zachodzi `zlib.crc32(msg + suffix) == 0xDEADBEEF`, co program wypisuje.

Funkcja `crc32_suffix` w kodzie jest celowo naiwną wersją brute force i nie powinna być używana do rzeczywistego znajdowania sufiksu. Właściwe rozwiązanie używa macierzy przejścia CRC i odwracania operacji.

## Wniosek

CRC nie zapewnia odporności na kolizje, przeciwobrazy ani chosen-prefix collision. Jest odpowiedni do wykrywania przypadkowych uszkodzeń, ale do ochrony przed przeciwnikiem trzeba użyć MAC albo AEAD.

Uruchom: `python zadanie09.py`.