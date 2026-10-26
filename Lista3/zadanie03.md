# Zadanie 3 - kolizja między dwoma rozłącznymi zbiorami

## Dowód wzoru

Mamy `r` chłopców i `r` dziewcząt. Każda para złożona z jednego chłopca i jednej dziewczynki ma taki sam prefiks z prawdopodobieństwem $1/2^b$. Liczba par krzyżowych wynosi $r^2$.

Prawdopodobieństwo, że konkretna para **nie** koliduje, to $1-2^{-b}$. Przybliżając zdarzenia jako niezależne, prawdopodobieństwo braku jakiejkolwiek kolizji wynosi:

$$P[brak]=\left(1-\frac1{2^b}\right)^{r^2}.$$

Korzystamy z granicy $(1-x)^n\approx e^{-nx}$ dla małego $x$:

$$P[brak]\approx e^{-r^2/2^b}.$$

Po odjęciu od 1 otrzymujemy:

$$P[collision]\approx1-e^{-r^2/2^b}.$$

Nie ma tu czynnika $1/2$, ponieważ nie porównujemy par wewnątrz jednego zbioru. Każdy chłopiec może być zestawiony z każdą dziewczynką.

## Praktyczny atak

Najpierw obliczamy prefiks dla wszystkich elementów pierwszego zbioru i zapisujemy je w słowniku. Potem obliczamy prefiksy drugiego zbioru i szukamy ich w słowniku. Otrzymana para jest kolizją między dokumentami z dwóch różnych grup.

Dla `b=32` znacząca szansa pojawia się, gdy $r^2$ jest porównywalne z $2^{32}$, czyli gdy $r$ jest rzędu $2^{16}=65536$.

## Program

`zadanie03.py` używa napisów `boy-*` i `girl-*` jako dwóch rozłącznych zbiorów. W zadaniu z HTML można w analogiczny sposób zastąpić je nazwami klas w obu dokumentach.

Uruchom: `python zadanie03.py`.