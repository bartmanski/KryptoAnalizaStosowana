# Zadanie 6 - fałszywy klucz z short ID

Docelowy short ID klucza Piotra to `598950b2`, czyli 32 bity. Scallion generuje kolejne klucze OpenPGP i sprawdza ich short ID, aż znajdzie zgodność.

Dla jednego losowego klucza prawdopodobieństwo trafienia wynosi $2^{-32}$. Po wygenerowaniu $q$ kluczy prawdopodobieństwo sukcesu wynosi:

$$1-(1-2^{-32})^q\approx1-e^{-q/2^{32}}.$$

Przybliżenie wynika z nierówności i granicy $(1-x)^q\approx e^{-qx}$ dla małego $x$. GPU zwiększa jedynie liczbę prób na sekundę; nie zwiększa prawdopodobieństwa pojedynczej próby.

Jeżeli ktoś sprawdza tylko short ID oraz napis User ID, może pomylić klucz atakującego z kluczem Piotra. Pełny fingerprint ma znacznie większą przestrzeń i trzeba go porównać niezależnym kanałem.

Skrypt jest bezpiecznym szkicem, ponieważ rzeczywiste generowanie wymaga zewnętrznego checkoutu Scallion, backendu GPU i dużej ilości czasu. Nie należy publikować ani używać fałszywego klucza do podszywania się pod inną osobę.

Uruchom: `python zadanie06.py --target 598950b2`.