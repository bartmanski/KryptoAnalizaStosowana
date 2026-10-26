# Kryptoanaliza stosowana 2026 - lista 3

Lista zawiera osobny skrypt Python i osobny opis Markdown dla każdego zadania:

- `zadanie01.py` oraz `zadanie01.md` do `zadanie14.py` oraz `zadanie14.md`;
- `README.md` jako zbiorczy opis.

## Uruchomienie

```text
python zadanie01.py
python zadanie02.py
...
python zadanie14.py
```

Skrypty używają wyłącznie biblioteki standardowej Pythona. Zadania 6, 7, 8 i 10 wymagają dodatkowych zewnętrznych narzędzi lub plików z kolizjami. Zadanie 12 wymaga załącznika `zad12.txt` z PDF.

## Najważniejsze wzory

Dla prefiksu hasha o długości $b$ bitów pojedyncza próba trafia z prawdopodobieństwem $2^{-b}$. Dla `q` elementów w jednym zbiorze prawdopodobieństwo kolizji wynosi w przybliżeniu:

$$P\approx1-e^{-q(q-1)/(2\cdot2^b)}.$$

Dla dwóch rozłącznych zbiorów po `r` elementów:

$$P\approx1-e^{-r^2/2^b}.$$

Drugi wzór nie ma czynnika $1/2$, ponieważ porównujemy wszystkie pary krzyżowe: każdy element pierwszego zbioru z każdym elementem drugiego.

## Wnioski

Skracanie hashy jest dopuszczalne dla niekrytycznych sum kontrolnych, ale nie dla identyfikacji kluczy, podpisów ani decyzji bezpieczeństwa. CRC32 jest liniową sumą kontrolną, nie kryptograficznym hashem. SHA-1 i MD5 mają znane praktyczne kolizje, dlatego nowe systemy powinny używać SHA-256 lub SHA-3 oraz pełnych fingerprintów.

Kolizje prefiksów, Evil32, SHAttered, SHA-1 is Shambles i Nostradamus pokazują różnicę między odpornością na kolizje pełnego hasha a bezpieczeństwem skróconego identyfikatora. Ukrywanie wariantów w HTML, PostScript i białych znakach pozwala zachować podobny wygląd plików mimo zmiany ich bajtowej reprezentacji.

## Materiały zewnętrzne

- SHAttered: `shattered.io` oraz publikacja o pierwszej kolizji SHA-1.
- Evil32: `evil32.com`, Scallion i prezentacja DEFCON 22.
- SHA-1 is Shambles: `sha-mbles.github.io`.
- CRC: Stigge, Plötz, Müller i Redlich, *Reversing CRC*.
- Nostradamus: Kelsey i Kohno, *Herding Hash Functions and the Nostradamus Attack*.