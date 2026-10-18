# Zadanie 4

Dla dwóch bloków zerowych i zerowego IV w CBC otrzymujemy:

$$c_1=E_K(0),\qquad c_2=E_K(c_1).$$

Ponowne szyfrowanie jednego bloku zera z IV równym $c_1$ daje $c'_1=E_K(c_1)=c_2$. Równość pozwala odróżnić CBC od losowej permutacji. Dla losowej permutacji taka relacja nie musi zachodzić.

Uruchom: `python zadanie04.py`.