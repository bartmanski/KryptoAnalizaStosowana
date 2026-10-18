# Zadanie 10

Losowanie wartości `0..i-1` wykonuje się przez pobranie $k=\lceil\log_2 i\rceil$ bitów. Wartości spoza zakresu są odrzucane, ponieważ $2^k$ zwykle nie dzieli się przez $i$.

Następnie algorytm Fishera-Yatesa wybiera element dla każdej pozycji od końca. Dzięki odrzucaniu każda permutacja ma takie samo prawdopodobieństwo.

Uruchom: `python zadanie10.py`.