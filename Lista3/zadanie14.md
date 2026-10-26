# Zadanie 14

Program oblicza trzy podwójne hashe SHA-256 i wykonuje ich XOR. Specjalnie dobrane czterobajtowe sufiksy pozwalają kontrolować część drugich digestów. W przykładzie XOR ma końcowe 128 bitów równych zero.

Nie jest to złamanie całego SHA-256. To kontrolowane, kosztowne przeszukiwanie wybranych bitów wyjścia, ilustrujące, że przy dużej mocy obliczeniowej można wymusić częściowe zależności między wynikami.

Uruchom: `python zadanie14.py`.