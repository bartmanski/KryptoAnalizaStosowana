# Zadanie 1 - kolizje prefiksów SHA-256 w HTML

## Co jest sprawdzane?

Hash jest funkcją, która z dowolnego pliku oblicza krótki, pozornie losowy ciąg bajtów. **Kolizja** oznacza dwa różne pliki z tym samym wynikiem. W zadaniu nie wymagamy pełnej kolizji SHA-256: porównujemy tylko pierwsze `b` bitów hasha.

Przykładowy dokument ma postać:

```html
<p class="x00000cd1">Jest bombowo!</p>
```

Zmieniając nazwę klasy, zmieniamy bajty dokumentu, a więc także jego hash, ale wygląd strony pozostaje taki sam.

## Dlaczego potrzeba około $2^b$ prób?

Jeżeli przechowujemy tylko `b` bitów, istnieje $N=2^b$ możliwych prefiksów. Dla jednego ustalonego dokumentu każdy nowy dokument trafia w konkretny prefiks z prawdopodobieństwem $1/N$. Dlatego znalezienie dokumentu pasującego do ustalonego hasha wymaga średnio $N=2^b$ prób.

W zadaniu szukamy jednak kolizji między dwoma zmienianymi dokumentami. Po wygenerowaniu około $q$ kandydatów liczba porównywanych par wynosi w przybliżeniu $q^2/2$. Każda para koliduje z prawdopodobieństwem $1/N$, więc oczekiwana liczba kolizji wynosi $q^2/(2N)$. Gdy ta wartość osiąga 1, dostajemy:

$$\frac{q^2}{2\cdot2^b}\approx1,
\qquad q\approx2^{b/2}.$$

To jest birthday bound, czyli granica paradoksu urodzin.

## Odpowiedź

Dla 24 bitów potrzeba średnio około $2^{12}=4096$ prób, dla 28 bitów około $2^{14}=16384$, a dla 32 bitów około $2^{16}=65536$. Są to wartości średnie, więc konkretny eksperyment może zakończyć się wcześniej albo później. Dla 32 bitów prawdopodobieństwo znalezienia kolizji po $q$ próbach wynosi:

$$P\approx1-e^{-q(q-1)/(2\cdot2^{32})}.$$

Pełny SHA-256 nie został złamany przez ten eksperyment. Problem powstaje dlatego, że aplikacja przechowuje tylko krótki prefiks, który ma znacznie mniejszą przestrzeń wartości.

## Program

`zadanie01.py` tworzy nazwy klas, oblicza prefiksy SHA-256 i zapisuje już znalezione wartości w słowniku. Wersja uruchomieniowa pokazuje wariant 24-bitowy; parametr `bits` można zmienić na 28 albo 32, a `limit` zwiększyć.

Uruchom: `python zadanie01.py`.