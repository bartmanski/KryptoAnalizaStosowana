# Zadanie 15

W CTR szyfrogram spełnia $C=P\oplus S$, gdzie $S$ jest strumieniem klucza. Przy ponownym IV/nonce:

$$C_1\oplus C_2=P_1\oplus P_2.$$

Znając drugi plaintext można wymusić dowolny tekst $P'_2$ przez:

$$C'_2=C_2\oplus P_2\oplus P'_2.$$

Skrypt konwertuje obrazy do RGBA, tworzy `xor.png`, wymusza tekst `I hate you!` w `modified.png` oraz zapisuje wizualizacje szyfrowania ECB i CBC jako `ecb.png` i `cbc.png`. ECB ujawnia powtarzalne wzory, CBC je maskuje, a ponowne użycie nonce w CTR jest krytycznym błędem.

Uruchom po umieszczeniu `obraz1.png` i `obraz2.png` w katalogu: `python zadanie15.py`.