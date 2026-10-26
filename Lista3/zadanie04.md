# Zadanie 4 - ukrywanie dowolnych bajtów w HTML

## Problem

Wydajne programy kolizyjne często tworzą dowolne bajty, w tym bajty spoza zakresu czytelnych znaków ASCII. Nie można ich bezpośrednio wstawić do zwykłego tekstu HTML, ponieważ mogą przerwać składnię dokumentu. Komentarz `<!-- -->` jest jednym rozwiązaniem, ale zadanie wymaga innego.

## Rozwiązanie: data URI i Base64

Base64 zamienia każde trzy bajty na cztery znaki należące do bezpiecznego alfabetu tekstowego. Nie zmienia informacji, tylko zwiększa rozmiar danych o około $4/3$.

HTML może zawierać zasób zapisany bezpośrednio w atrybucie:

```html
<img src="data:application/octet-stream;base64,...">
```

Przeglądarka traktuje zawartość jako dane zasobu. Jeśli dane nie są używane do wyświetlenia albo obraz ma neutralny wygląd, użytkownik może nie zauważyć ukrytego ciągu. To nie jest szyfrowanie: każdy może odczytać Base64 i wykonać dekodowanie.

## Dowód odwracalności

Base64 jest kodowaniem blokowym. Dla każdych trzech bajtów algorytm zapisuje ich 24 bity jako cztery grupy po 6 bitów. Każda grupa jest reprezentowana jednym znakiem alfabetu Base64. Ponieważ zapisuje się wszystkie 24 bity, dekodowanie odzyskuje dokładnie pierwotne bajty, z wyjątkiem jawnie oznaczonego paddingu `=` na końcu.

`zadanie04.py` koduje bajty od `0x00` do `0xff`, umieszcza je w `data:` URI i następnie odzyskuje. Atrybut HTML jest innym miejscem przechowywania niż komentarz.

Uruchom: `python zadanie04.py`.