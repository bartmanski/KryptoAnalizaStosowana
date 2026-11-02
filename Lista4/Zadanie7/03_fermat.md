# Mała różnica `|p - q|` — faktoryzacja Fermata

Zapisujemy

```text
n = p q = ((p + q) / 2)^2 - ((p - q) / 2)^2 = x^2 - y^2.
```

Gdy `p` i `q` są blisko siebie, `x = (p + q)/2` jest niewiele większe od
`sqrt(n)`. Algorytm zaczyna więc od `x = ceil(sqrt(n))` i zwiększa `x`,
aż `x^2 - n` stanie się kwadratem `y^2`. Wtedy
`p = x-y`, `q = x+y`.

Zwykłe szukanie dzielnika większego od `sqrt(n)` może wymagać około
`p - sqrt(n)` prób, czyli w najgorszym przypadku rzędu `sqrt(n)`.
Fermat wykonuje około

```text
(p + q)/2 - sqrt(n) ~= (p - q)^2 / (8 sqrt(n))
```

iteracji. Przy małym `|p-q|` jest to ogromna różnica; dla losowych,
równych rozmiarów czynników różnica nie jest mała i atak traci przewagę.
