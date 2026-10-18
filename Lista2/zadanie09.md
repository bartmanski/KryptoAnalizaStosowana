# Zadanie 9

CBC nie zapewnia integralności. Zmiana nieparzystego bloku szyfrogramu:

$$c'_{2i-1}=c_{2i-1}\oplus p_{2i}\oplus p'_{2i}$$

powoduje, że blok $p_{2i}$ zostanie zmieniony na $p'_{2i}$. Blok poprzedni staje się nieprzewidywalny, ponieważ zmienił się argument deszyfrowania.

Skrypt pokazuje uszkodzony pierwszy blok i kontrolowaną zmianę drugiego bloku.

Uruchom: `python zadanie09.py`.