# Zbyt małe `p` lub `q`

Bezpieczeństwo RSA zależy także od rozmiaru obu czynników. Jeżeli jeden z
nich jest mały, nie trzeba faktoryzować całego dużego `n`: przeszukujemy
potencjalne wartości tego czynnika do znanego lub rozsądnego limitu.
Gdy znajdziemy `p`, drugi czynnik to `q = n // p`, a klucz prywatny
otrzymujemy tak samo jak przy pełnej faktoryzacji:

```text
phi(n) = (p - 1)(q - 1),  d = e^(-1) mod phi(n).
```

`02_male_p_q.py` udostępnia funkcję z limitem wyszukiwania. Ograniczenie
limitu jest istotne: dla dużego, losowego czynnika taki atak nie jest
praktyczny.
