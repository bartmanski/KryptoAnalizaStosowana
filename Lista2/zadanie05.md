# Zadanie 5

Szyfrowanie IV osobnym kluczem $K'$ usuwa prostą zależność używaną w distinguisherze z zadania 4. Najlepiej, gdy $K'$ jest niezależny od $K$ i losowy.

ESSIV używa zwykle $K'=MD5(K)$, a wariant komplementu $K'=K\oplus1^{128}$. Są to deterministyczne sposoby rozdzielenia kluczy, ale nie zastępują formalnego KDF. MD5 nie powinien być wybierany do nowych konstrukcji.

Uruchom: `python zadanie05.py`.