# Zadanie 6

Dla $q$ bloków z przestrzeni $2^n$ przybliżone prawdopodobieństwo kolizji wynosi:

$$P\approx1-e^{-q(q-1)/(2\cdot2^n)}.$$

Dla bloków 8-bajtowych kolizje są istotne już dla dużych plików, a dla 16-bajtowych występują znacznie rzadziej. Zmiana klucza co 1 MB ogranicza liczbę bloków analizowanych jednym kluczem, ale każdy fragment nadal może zawierać kolizję.

ESSIV wylicza IV sektora z numeru sektora i osobnego klucza, ograniczając przewidywalność IV. CBC-ESSIV nie zapewnia jednak uwierzytelnienia danych.

Uruchom: `python zadanie06.py`.