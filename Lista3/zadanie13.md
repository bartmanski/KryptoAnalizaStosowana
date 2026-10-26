# Zadanie 13

Atak Nostradamusa, czyli herding, zaczyna się od przygotowania wielu stanów końcowych połączonych w strukturę diamentu. Atakujący publikuje wspólny hash, zanim pozna przyszły prefiks.

Po poznaniu prefiksu znajduje blok przejściowy do jednego ze stanów diamentu, a następnie dopisuje wybraną, sensowną treść. W efekcie końcowy hash zgadza się z wcześniejszą przepowiednią.

Ta idea może być użyta do kolizji prefiksów, ale koszt przygotowania rośnie wraz z długością prefiksu i wymaganym poziomem bezpieczeństwa.

Uruchom: `python zadanie13.py`.