# Mały moduł `n`

Jeśli `n = p q` ma zbyt mało bitów, można znaleźć jego dzielnik przez
zwykłe dzielenie próbne. Wystarczy sprawdzać kolejne liczby pierwsze (w
implementacji poniżej sprawdzane są wszystkie nieparzyste dzielniki) do
`floor(sqrt(n))`. Po otrzymaniu `p` i `q` liczymy

```text
phi(n) = (p - 1)(q - 1),  d = e^(-1) mod phi(n),  m = c^d mod n.
```

Szyfrogram 5 ma mały moduł, więc ten atak odzyskuje jego czynniki bez
kosztownej faktoryzacji dużych liczb.
