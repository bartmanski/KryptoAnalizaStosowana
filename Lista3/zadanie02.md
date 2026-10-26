# Zadanie 2 - kolizje przez zmianę koloru

## Model matematyczny

Kolor zapisany jako `#RRGGBB` ma 24 bity, czyli $2^{24}$ możliwych wariantów. Dla `q` różnych dokumentów i prefiksu hasha długości `b` bitów prawdopodobieństwo, że wystąpi przynajmniej jedna kolizja, jest dokładnie:

$$P=1\cdot\left(1-\frac1{2^b}\right)\cdot\left(1-\frac2{2^b}\right)\cdots\left(1-\frac{q-1}{2^b}\right),$$

co jest prawdopodobieństwem braku kolizji. Zatem:

$$P[collision]=1-\prod_{i=0}^{q-1}\left(1-\frac{i}{2^b}\right).
$$

Dla znacznie mniejszych `q` niż $2^b$ stosujemy przybliżenie:

$$P[collision]\approx1-e^{-q(q-1)/(2\cdot2^b)}.$$

Wynika ono z przybliżenia $\ln(1-x)\approx-x$ dla małego $x$.

## Odpowiedzi dla 32, 48 i 64 bitów

Dla 32 bitów wystarcza około $2^{16}=65536$ wariantów, aby prawdopodobieństwo było znaczące. Dla 48 bitów potrzeba około $2^{24}=16\,777\,216$ wariantów, a dla 64 bitów około $2^{32}$ wariantów. Jeden kolor RGB daje tylko $2^{24}$ wariantów, więc nie wystarcza do efektywnego ataku na 64-bitowy prefiks.

Można zwiększyć liczbę wariantów, dodając kolejne deklaracje CSS, atrybuty, nieużywane reguły lub kilka niezależnych kolorów. Jeżeli mamy $m$ niezależnych kolorów, przestrzeń ma rozmiar $(2^{24})^m=2^{24m}$.

## Time-memory tradeoff

Zamiast porównywać każdy nowy dokument ze wszystkimi wcześniejszymi, zapisujemy parę `prefiks -> kolor` w słowniku. Sprawdzenie, czy prefiks już wystąpił, jest średnio stałoczasowe. Płacimy pamięcią, ale czas spada z porównywania wielu par do około jednego sprawdzenia na kandydata.

## Program

`zadanie02.py` zmienia kolor, oblicza SHA-256 i prowadzi słownik prefiksów. W kodzie ustawiono 32 bity, ponieważ taki eksperyment kończy się szybko. Dla 48 lub 64 bitów trzeba zwiększyć przestrzeń wariantów, a nie tylko powiększyć sześciocyfrowy kolor.

Uruchom: `python zadanie02.py`.