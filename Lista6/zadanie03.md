# Zadanie 3 — atak Bleichenbachera dla klucza 1024-bitowego

Plik [zadanie03.py](zadanie03.py) wykonuje ten sam uproszczony atak
Bleichenbachera co Zadanie 2, ale dla `RSAkey2` i `cipher2.txt` z archiwum
`padding.tar.xz`. Klucz ma 1024 bity, a wyrocznia sprawdza warunek:

```text
2B <= m <= 3B - 1
```

Wynik jest zapisywany do pliku `zadanie03_wynik.txt`. Program zapisuje:

- odzyskany blok PKCS#1 v1.5 w hex,
- odzyskaną wiadomość,
- liczbę zapytań do wyroczni,
- czas trwania ataku.

Uruchomienie z katalogu repozytorium:

```powershell
.\.venv\Scripts\python.exe .\Lista6\zadanie03.py
```

Atak dla klucza 1024-bitowego może wykonywać się długo, ponieważ każde
zapytanie symuluje odszyfrowanie RSA kluczem prywatnym. Program wypisuje
postęp wyszukiwania kolejnych `s` i zapisuje plik wynikowy dopiero po
zakończeniu ataku.

Pełną wyrocznię uruchamia [zadanie03_pelna.py](zadanie03_pelna.py):

```powershell
.\.venv\Scripts\python.exe .\Lista6\zadanie03_pelna.py
```

Ta wersja sprawdza cały format PKCS#1 v1.5 i zapisuje wynik do
`zadanie03_pelna_wynik.txt`. Dla klucza 1024-bitowego może wykonywać się
znacznie dłużej niż wersja uproszczona.
