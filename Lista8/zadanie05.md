# Zadanie 5 - QUIC i HTTP/3

## Oficjalne źródła

- [RFC 8999](https://www.rfc-editor.org/rfc/rfc8999)
- [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000)
- [RFC 9001](https://www.rfc-editor.org/rfc/rfc9001)
- [RFC 9002](https://www.rfc-editor.org/rfc/rfc9002)
- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111)
- [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112)
- [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113)
- [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114)
- [RFC 9369](https://www.rfc-editor.org/rfc/rfc9369)

## TCP

TCP zapewnia niezawodną kolejkę bajtów, numerację sekwencji i sterowanie
przeciążeniem. Jego ograniczenia względem współczesnej sieci to:

- blokowanie HOL po utracie jednego segmentu;
- ręczne mieszanie loss recovery i szyfrowania;
- opóźnienia nawiązywania połączenia i często osobne TCP + TLS;
- tworzenie nowego połączenia po zmianie adresu sieciowego;
- klasyczny „3-way handshake” i dodatkowy handshake TLS.

## QUIC

QUIC jest transportem pracującym nad UDP. RFC 8999–9002 definiują architekturę
i wersjonowanie QUIC, natomiast HTTP/3 jest odwzorowaniem semantyki HTTP
na strumienie QUIC. QUIC integruje szyfrowanie TLS 1.3 i transport:

- 0-RTT dla wcześniej znanego serwera;
- 1-RTT przy pierwszym połączeniu;
- niezależne strumienie QUIC, więc utrata jednego strumienia nie blokuje
  wszystkich pozostałych;
- Connection ID pozwalające kontynuować połączenie mimo zmiany ścieżki IP;
- przesyłanie potwierdzeń i odporność na reordering;
- szyfrowanie prawie wszystkich pól, ograniczające zmiany pośredników;
- natywna obsługa sterowania przeciążeniem i błędów.

HTTP/3 przenosi nagłówki do ram QPACK i obsługuje strumienie strona.
QPACK zachowuje kompresję podobną do HPACK, ale uwzględnia różne strumienie
i nie blokuje wszystkich strumieni na jednym synchronizowanym bloku.

## Co HTTP/3 rozwiązuje względem HTTP/2

HTTP/2/TLS/TCP ma wielkie ograniczenie, że wszystkie strumienie HTTP/2
są współdzielonymi danymi jednego strumienia TCP. Pakiet utracony w jednym
z nich może opóźnić wszystkie pozostałe.

HTTP/3:

- usuwa powiązanie strumieni aplikacji z jednym strumieniem TCP;
- nie blokuje strumieni HTTP przez utracone dane innych strumieni;
- integruje 0-RTT/1-RTT z TLS;
- przechodzi przez UDP i jest mniej podatny na pewne bariery urządzeń
  pośrednich;
- lepiej działa przy zmianie sieci i utracie pakietów.

## Ograniczenia i praktyczne znaczenie

QUIC nie usuwa problemu utraty pakietów ani przeciążenia sieci. Wymaga
routerów i firewalli obsługujących UDP; niektóre sieci blokują UDP/443.
Szyfrowanie utrudnia urządzeniom pośrednim dostosowanie protokołu i wymaga
telemetrii na innej warstwie.
