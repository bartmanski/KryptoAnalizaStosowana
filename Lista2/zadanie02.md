# Zadanie 2

PKCS#7 dopisuje od 1 do 16 bajtów o wartości równej liczbie dopisanych bajtów. W CBC:

$$p_i=D_K(c_i)\oplus c_{i-1}.$$

Modyfikując poprzedni blok można wymuszać końcówki `01`, `0202`, `030303` itd. Oracle informuje tylko, czy padding jest poprawny, dlatego kolejne bajty tekstu jawnego można odzyskać bez znajomości klucza. Jest to atak padding oracle.

`zadanie02.py` generuje klucz i IV, uruchamia oracle oraz odzyskuje tekst jawny. W praktyce należy używać jednolitych komunikatów błędów i AEAD, np. AES-GCM.

Uruchom: `python zadanie02.py`.