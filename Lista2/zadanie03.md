# Zadanie 3

CBC jest plastyczny. Aby zmienić blok $p_i$ na $p'_i$, atakujący może ustawić:

$$c'_{i-1}=c_{i-1}\oplus p_i\oplus p'_i.$$

Pierwszy blok można zmienić przez modyfikację IV. Poprzedni blok plaintextu zostanie uszkodzony, ale wybrany blok będzie miał żądaną treść.

W zmodyfikowanym trybie pierwszy blok używa $E_K(IV)$ zamiast IV. Eve nie zna tej wartości, więc nie potrafi przewidzieć zmiany pierwszego bloku. Nie zapewnia to jednak pełnej integralności całej wiadomości; właściwe rozwiązanie to AEAD.

Uruchom: `python zadanie03.py`.