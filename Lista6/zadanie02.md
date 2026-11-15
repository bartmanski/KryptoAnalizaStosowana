# Zadanie 2 — atak Bleichenbachera

Plik [zadanie02.py](zadanie02.py) implementuje uproszczony atak
Bleichenbachera na RSA z paddingiem PKCS#1 v1.5. Program korzysta z danych
`padding.tar.xz` dołączonych do zadania: klucza `RSAkey1` oraz szyfrogramu
`cipher1.txt`.

## Wyrocznia

Blok PKCS#1 v1.5 ma postać:

```text
00 02 PS 00 DATA
```

W zadaniu wyrocznia odpowiada tylko, czy odszyfrowana liczba `m` należy do
przedziału:

```text
2B <= m <= 3B - 1
```

gdzie `B = 2^(8*(k-2))`, a `k` to długość modułu RSA w bajtach. W kodzie
wyrocznia używa klucza prywatnego tylko do symulacji niedostępnego
serwera.

## Działanie ataku

RSA jest multiplikatywnie homomorficzne:

```text
Dec(c * s^e mod n) = m*s mod n
```

Atak szuka takich mnożników `s`, dla których odpowiedź wyroczni jest
pozytywna. Odpowiedzi `False` są bardzo częste, dlatego program mierzy
czas każdego wyszukiwania `s` i wypisuje liczbę sprawdzonych wartości.
Każda pozytywna odpowiedź daje nierówność:

```text
2B <= m*s - r*n <= 3B-1
```

dla pewnego całkowitego `r`. Z tej nierówności kod wyznacza nowe
przedziały możliwych wartości `m`, a następnie przecina je z poprzednimi.
W kolejnych etapach:

1. wyszukiwany jest pierwszy poprawny `s`, zaczynając od
   `ceil((n+2B)/(3B-1))`,
2. przy wielu przedziałach sprawdzane są kolejne wartości `s`,
3. przy jednym przedziale wybierane jest `r`, a następnie `s` jest
   szukane w przedziale
   `ceil((2B+rn)/b_(i-1)) <= s <= floor((3B-1+rn)/a_(i-1))`,
4. atak kończy się, gdy przedział zawiera jedną wartość.

Wyniki wyszukiwania są oznaczane jako `faza 1`, `faza 2` lub `faza 3`
i zawierają znalezione `s`, liczbę prób oraz czas wyszukiwania.

Na końcu program zamienia odzyskane `m` na pełny blok i usuwa padding,
odzyskując dane aplikacyjne.

## Uruchomienie

W PowerShellu, z katalogu repozytorium:

```powershell
.\.venv\Scripts\python.exe .\Lista6\zadanie02.py
```

Program wypisuje długość klucza, odzyskany blok PKCS#1, wiadomość oraz
liczbę zapytań do wyroczni. Dla danych z `cipher1.txt` jest to mały
wariant demonstracyjny, dlatego atak powinien zakończyć się po kilku
tysiącach zapytań.

## Pełna wyrocznia

Wersja [zadanie02_pelna.py](zadanie02_pelna.py) sprawdza cały format
PKCS#1 v1.5: prefiks `00 02`, co najmniej osiem niezerowych bajtów
paddingu, separator `00` oraz niepuste dane. Wynik zapisuje do
`zadanie02_pelna_wynik.txt`.

```powershell
.\.venv\Scripts\python.exe .\Lista6\zadanie02_pelna.py
```
