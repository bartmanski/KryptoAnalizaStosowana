# Zadanie 5
# Zadanie 5 - atak na short ID GnuPG

## Czym jest short ID?

Klucz OpenPGP ma długi fingerprint. Short ID to tylko 32-bitowy fragment identyfikatora, zwykle przedstawiany jako 8 cyfr szesnastkowych. Jest wygodny do wyświetlenia, ale nie jest wystarczająco długi, aby jednoznacznie identyfikować klucz w obecności aktywnego przeciwnika.

## Prawdopodobieństwo przypadkowej kolizji

Dla `q` kluczy mamy $q(q-1)/2$ par. Każda para ma prawdopodobieństwo $2^{-32}$ równości short ID. Zatem oczekiwana liczba kolizji wynosi około $q(q-1)/(2\cdot2^{32})$, a prawdopodobieństwo przynajmniej jednej kolizji:

$$P\approx1-e^{-q(q-1)/(2\cdot2^{32})}.$$

Dla kilkudziesięciu kluczy jest ono małe, dlatego short ID może wyglądać na praktycznie bezpieczne. To jednak argument przeciw przypadkowym błędom, nie przeciw celowemu wyszukiwaniu.

## Atak Evil32

Atakujący generuje wiele własnych kluczy, aż znajdzie klucz, którego short ID jest równe short ID zaufanego klucza. Następnie może rozpowszechniać własny klucz pod tym samym krótkim numerem. Program lub człowiek wybierający klucz tylko po short ID może wybrać fałszywy klucz.

Właściwa obrona to porównanie pełnego fingerprintu, najlepiej otrzymanego drugim kanałem. Short ID może służyć jako skrót do wyszukiwania, ale nie jako dowód tożsamości.

Uruchom: `python zadanie05.py`.