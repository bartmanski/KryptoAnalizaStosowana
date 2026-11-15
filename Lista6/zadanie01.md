# Zadanie 1 — ataki RSA z wyroczniami half i parity

Plik [zadanie01.py](zadanie01.py) implementuje dwa ataki na RSA bez
paddingu i uruchamia demonstrację dla klucza 1024-bitowego.

## Model RSA i wyrocznie

Niech:

```text
c = m^e mod n
```

Atakujący zna `(n, e, c)`, ale nie zna klucza prywatnego ani `m`. Może
wysyłać zmodyfikowane szyfrogramy do wyroczni, która je odszyfrowuje.

* **Wyrocznia parity** zwraca `True`, gdy odszyfrowana liczba jest parzysta.
* **Wyrocznia half** zwraca `True`, gdy odszyfrowana liczba jest mniejsza
  niż `n / 2`.

W prawdziwym systemie odpowiedzi tego typu nie powinny być dostępne
atakującemu. Demonstracja celowo korzysta z `key.d` tylko wewnątrz
wyroczni.

## Atak parity

RSA jest homomorficzne multiplikatywnie, więc dla dowolnego `s`:

```text
Dec(c * s^e mod n) = s*m mod n
```

Dla `s = 2` i nieparzystego `n` zachodzi:

```text
2m mod n jest parzyste  <=>  m < n/2
2m mod n jest nieparzyste <=> m >= n/2
```

Każda odpowiedź wyroczni wybiera jedną połowę aktualnego przedziału
możliwych wartości `m`. Kod wykonuje to iteracyjnie, używając `Fraction`,
żeby nie tracić informacji przez zaokrąglenia całkowite.
W tej wyspecjalizowanej wersji po każdym kroku przechowywany jest jeden
przedział. Wyrocznia `parity` nie odzyskuje sufiksu wiadomości: zwraca
pojedynczy bit parzystości, który dzięki kolejnym mnożeniom przez `2`
przekłada się na wybór połowy przedziału (czyli informację o położeniu
`m`, a nie bezpośrednio o jego bitach najmłodszych).

Wariant z dowolnymi mnożnikami `s` może wymagać przechowywania sumy wielu
przedziałów, ponieważ warunek modulo `n` może mieć kilka wartości `r`.

### Skąd bierze się informacja o parzystości?

Niech:

```text
2^i*m = r*n + t,    0 <= t < n
```

Wtedy `t = 2^i*m mod n` jest wartością przekazywaną do wyroczni. Dla
`i >= 1` liczba `2^i*m` jest parzysta, a moduł RSA `n` jest nieparzysty,
więc:

```text
parity(t) = parity(r)
```

Wyrocznia mówi zatem, czy `floor(2^i*m/n)` jest parzyste czy nieparzyste.
Jeśli znormalizujemy wiadomość do `x = m/n`, to
`floor(2^i*x) mod 2` jest kolejnym bitem rozwinięcia binarnego `x`.
Znane wcześniejsze bity określają aktualny przedział `x`, a nowa odpowiedź
wybiera jego dolną albo górną połowę.

Przykładowo dla `n = 101` i `m = 37`:

```text
i=1: 2*m mod 101 = 74  -> parzyste -> m < 101/2
i=2: 4*m mod 101 = 47  -> nieparzyste -> m należy do górnej połowy
```

Nie są to bezpośrednio najmłodsze bity liczby `m`; są to bity położenia
`m/n` w przedziale `[0, 1)`.

## Atak half

W tym wariancie najpierw pytamy wyrocznię dla oryginalnego szyfrogramu,
więc znamy początkową połówkę, w której znajduje się `m`. Następnie
wyrocznia bezpośrednio informuje, czy

```text
(s*m mod n) < n/2.
```

Kod zwiększa `s` kolejno: `2, 4, 8, ...`. Dla każdego aktualnego
przedziału rozważa wartości `k`, dla których `k*n <= s*m < (k+1)*n`.
Odpowiedź wyroczni wybiera odpowiedni podprzedział:

```text
k*n <= s*m < k*n + n/2       (odpowiedź True)
k*n + n/2 <= s*m < (k+1)*n   (odpowiedź False)
```

Przedziały są następnie przecinane i scalane. Dzięki znajomości pierwszej
połówki w typowej wersji pozostaje jeden przedział kandydatów; implementacja
obsługuje jednak także rozcięcie na kilka przedziałów wynikające z redukcji
modulo `n`. Po wystarczającej liczbie zapytań pozostaje jedna całkowita
wartość `m`; dodatkowo jest ona weryfikowana przez `m^e mod n == c`.

## Uruchomienie i oczekiwany wynik

W środowisku z zainstalowanym `pycryptodome`:

```text
.\.venv\Scripts\python.exe .\Lista6\zadanie01.py
```

W PowerShellu cudzysłowy są potrzebne tylko wokół ścieżki interpretera,
jeśli zawiera spacje — nie należy poprzedzać ich backslashem ani wpisywać
ich jako części argumentu:

```powershell
& "C:\Users\Bartosz Kebel\Desktop\KryptoAnalizaStosowana\.venv\Scripts\python.exe" `
  "C:\Users\Bartosz Kebel\Desktop\KryptoAnalizaStosowana\Lista6\zadanie01.py"
```

Program za każdym uruchomieniem generuje nowy klucz RSA 1024-bitowy,
odzyskuje tę samą wiadomość obiema metodami i sprawdza wyniki przez
`assert`. Liczba zapytań jest rzędu długości klucza, czyli około 1024
dla każdego ataku. W trakcie działania program wypisuje po każdym
zapytaniu przedział kandydatów dla `parity`, a dla `half` liczbę i zakres
aktualnych przedziałów kandydatów oraz sumaryczną liczbę wartości całkowitych
w tych przedziałach. Żadna z tych wyroczni nie odzyskuje bezpośrednio
prefiksu ani sufiksu tekstu; odzyskiwana jest liczba `m`.
