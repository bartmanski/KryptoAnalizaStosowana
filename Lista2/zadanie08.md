# Zadanie 8

Przewidywalne, kolejne IV-y umożliwiają watermarking. Dla parzystego $N$ zachodzi:

$$N\oplus0=(N+1)\oplus1.$$

Dlatego teksty `0^128` oraz `0^127 || 1` dają ten sam argument pierwszej funkcji AES i ten sam szyfrogram. Dla nieparzystego $N$ zamienia się role tekstów. Grupowanie wielu testów może kodować UUID; przypadkowe odtworzenie m-bitowego kodu ma prawdopodobieństwo $2^{-m}$.

Uruchom: `python zadanie08.py`.