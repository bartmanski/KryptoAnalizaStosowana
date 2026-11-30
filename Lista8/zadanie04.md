# Zadanie 4 - HTTP/2

## Oficjalne źródła

- [RFC 7540 - HTTP/2](https://www.rfc-editor.org/rfc/rfc7540)
- [RFC 8740 - HTTP/2 over QUIC](https://www.rfc-editor.org/rfc/rfc8740)
- [RFC 9113 - HTTP/2](https://www.rfc-editor.org/rfc/rfc9113)
- [Dokumentacja SPDY w Chromium](https://chromium.googlesource.com/chromium/src/+/refs/heads/main/net/spdy/)

## Slajd 1 - Cel HTTP/2

HTTP/2 definiuje nową ramową reprezentację protokołu HTTP. Zachowuje
semantykę HTTP/1.1, czyli metody, nagłówki, kody statusu i zasoby, ale
zmienia sposób ich przesyłania. Główne cele to mniej opóźnień, mniejszy
nadwyżkowy koszt nagłówków i lepsza równoległość.

## Slajd 2 - Ograniczenia HTTP/1.1

| Ograniczenie | Przyczyna | Skutek |
|---|---|---|
| Tekstowe i powtarzalne nagłówki | Każda odpowiedź przesyła pełne pola | Więcej bajtów i transferu |
| Kolejkowanie odpowiedzi | HTTP/1.1 trzyma kolejność odpowiedzi | Jeden duży zasób opóźnia pozostałe |
| Mała równoległość | Jedna odpowiedź zajmuje strumień połączenia | Przeglądarki otwierają wiele połączeń TCP |
| Brak standardowej kontroli zasobów | Brak kontroli priorytetów i przepływu | Trudniejsza optymalizacja |

Pipelining był możliwością wysłania kolejnych żądań przed odpowiedzią,
ale pozostał podatny na head-of-line blocking i różnice w implementacjach
serwerów oraz proxy.

## Slajd 3 - Co zmieniło HTTP/2

### Multiplexing

Jedno połączenie może przenosić jednocześnie wiele strumieni. Każdy
strumień ma własny identyfikator, a ramy `HEADERS` i `DATA` mieszają się
na jednym połączeniu.

### Kompresja HPACK

HPACK wykorzystuje statyczny słownik i dynamiczny słownik nagłówków.
Powtarzające się pola można zakodować jako indeksy, co zmniejsza rozmiar
kolejnych żądań i odpowiedzi.

### Kontrola przepływu i priorytetów

HTTP/2 umożliwia sterowanie przepływem niezależnie dla strumieni i
połączenia. Priorytety opisują zależności i wagę strumieni, ale nie
gwarantują absolutnej kolejności dostarczenia.

### Binarny protokół

Ramy są binarne i zawierają długość, typ oraz identyfikator strumienia.
Protokół jest łatwiejszy do precyzyjnego parsowania niż liniowy, tekstowy
format HTTP/1.1.

### Server push

Serwer może wysłać zasób przewidziany jako potrzebny dla strony. To
mechanizm protokołu, lecz przeglądarki i aplikacje często ograniczają
push, ponieważ może spowodować niepotrzebny transfer.

## Slajd 4 - Czego HTTP/2 nie usunął

HTTP/2 nadal działa nad TCP. Strumienie HTTP/2 są częścią jednego
strumienia bajtów TCP:

- utrata jednego segmentu TCP może opóźnić wszystkie strumienie HTTP/2;
- przepustowość i sterowanie przeciążeniem są wspólne dla połączenia;
- przełączenie sieci może wymagać ponownego utworzenia transportu;
- jeden duży zasób może zajmować przepustowość wielu strumieni;
- server push nie jest automatycznie optymalizacją i wymaga polityki serwera.

To ograniczenie nazywa się transportowym head-of-line blocking.

## Slajd 5 - Porównanie ze SPDY

SPDY był prototypem Google'a i był źródłem wielu pomysłów HTTP/2:
multiplexingu, kompresji nagłówków i server push.

HTTP/2 ujednolicił te pomysły w niezależnej specyfikacji IETF.
Definiuje dokładne typy ramek, kompresję HPACK, sterowanie przepływem,
priorytety i mechanizmy błędów.

## Slajd 6 - Wniosek

HTTP/2 rozwiązuje część problemów HTTP/1.1:

- brak multiplexingu;
- powtarzanie i duży rozmiar nagłówków;
- brak standardowej kontroli przepływu;
- brak pełnej równoległości w jednym połączeniu tekstowym.

Nie rozwiązuje jednak problemu wspólnego strumienia TCP i utraty segmentu.
HTTP/3 przenosi multiplexing do QUIC/UDP i usuwa wszystkie strumienie HTTP
z jednej kolejki TCP.
