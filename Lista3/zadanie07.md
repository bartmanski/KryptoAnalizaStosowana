# Zadanie 7 - SHAttered

SHA-1 przetwarza wiadomość blokami i przechowuje stan wewnętrzny. Autorzy SHAttered wykorzystali analizę różnicową: przygotowali dwa różne bloki, których różnice przechodzą przez operacje SHA-1 tak, aby po ich przetworzeniu oba obliczenia miały ten sam stan.

Od tego miejsca można dopisać identyczną resztę wiadomości. Oba pliki są różne, lecz końcowy digest SHA-1 jest taki sam. Jest to **kolizja**, a nie preimage: atakujący wybiera oba pliki jednocześnie, zamiast odwracać hash dla wcześniej ustalonej wiadomości.

Znaczenie praktyczne jest poważne dla podpisów. Jeżeli podpisywano tylko SHA-1 dokumentu, można przygotować dokument niewinny i dokument szkodliwy o tym samym hash-u, a następnie użyć podpisu z pierwszego dla drugiego. Dlatego SHA-1 należy zastąpić SHA-256, SHA-3 lub innym współczesnym algorytmem.

`zadanie07.py` oblicza SHA-1 oficjalnej pary `shattered-1.pdf` i `shattered-2.pdf`, gdy pliki są obecne. Sam generator kolizji nie jest implementowany, bo wymaga specjalistycznego kodu i dużych zasobów.