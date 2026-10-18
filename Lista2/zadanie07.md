# Zadanie 7

W losowej permutacji długość cyklu zawierającego wylosowany punkt jest jednostajna na zbiorze $\{1,\ldots,2^n\}$. Stąd:

$$E[k]=\frac{1+2^n}{2}=2^{n-1}+\frac12.$$

Prawdopodobieństwo kolizji w OFB zależy od liczby wygenerowanych bloków i rozmiaru bloku. Dla AES-128 i 1 TB jest bardzo małe. Dla Blowfisha, który ma blok 64-bitowy, 1 TB przekracza praktyczny limit urodzinowy około $2^{32}$ bloków.

Uruchom: `python zadanie07.py`.