# Zadanie 3 - HTTP/1.1

## Oficjalne źródła

- [RFC 2068](https://www.rfc-editor.org/rfc/rfc2068)
- [RFC 2616](https://www.rfc-editor.org/rfc/rfc2616)
- [RFC 7230](https://www.rfc-editor.org/rfc/rfc7230)
- [RFC 7231](https://www.rfc-editor.org/rfc/rfc7231)
- [RFC 7232](https://www.rfc-editor.org/rfc/rfc7232)
- [RFC 7233](https://www.rfc-editor.org/rfc/rfc7233)
- [RFC 7234](https://www.rfc-editor.org/rfc/rfc7234)
- [RFC 7235](https://www.rfc-editor.org/rfc/rfc7235)
- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111)
- [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112)

## Format wiadomości

W HTTP/1.1 żądanie ma linię startową, nagłówki, pustą linię i opcjonalne
ciało:

```http
GET /index.html HTTP/1.1
Host: www.crypto.example
Accept: text/html

```

Nagłówki mają postać `Nazwa: wartość`; nazwy są niewrażliwe na wielkość
liter, natomiast wartości często mają sens zależny od nagłówka.
Odpowiedź ma linię statusu:

```http
HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: 123

<treść>
```

## Metody żądań

- `GET` - pobiera reprezentację;
- `HEAD` - jak `GET`, ale bez ciała;
- `POST` - przetwarza dane przekazane w ciele;
- `PUT` - zastępuje reprezentację zasobu;
- `PATCH` - częściowo zmienia reprezentację;
- `DELETE` - usuwa zasób;
- `OPTIONS` - opisuje dozwolone metody i komunikację;
- `CONNECT` - ustanawia tunel;
- `TRACE` - wykonuje diagnostyczną pętlę zwrotną.

Metody **bezpieczne** — zwykle GET, HEAD, OPTIONS i TRACE — nie zmieniają
stanów aplikacji w założonym modelu serwera. Idempotentność oznacza, że
wielość identycznych wywołań ma taki sam wynik jak jedno: są nią PUT i
DELETE, a także bezpieczne metody GET/HEAD/OPTIONS/TRACE. POST i PATCH
zwykle nie są idempotentne, choć każdy PATCH może być zaprojektowany tak,
aby nim był.

## Kody statusu

- `1xx` - informacja;
- `2xx` - sukces (`200 OK`, `201 Created`, `204 No Content`);
- `3xx` - przekierowanie (`301`, `302`, `304`);
- `4xx` - błąd po stronie klienta (`400`, `401`, `403`, `404`);
- `5xx` - błąd serwera (`500`, `502`, `503`).

## Przyspieszanie HTTP/1.1

**Persistent connections** utrzymują jedno połączenie TCP dla kolejnych
żądań i odpowiedzi. HTTP/1.1 domyślnie używa połączeń trwałych;
`Connection: close` i `Connection: keep-alive` mają wpływ na zarządzanie
połączeniem. Limit to główne nagłówki i kolejność: blokowanie pierwszą
odpowiedzią i ograniczona równoległość w wielu połączeniach.

**Chunked transfer encoding** pozwala przesłać odpowiedź bez wcześniejszego
znania `Content-Length`. Dane są dzielone na bloki z rozmiarami w ASCII,
po których może wystąpić pusta końcówka z nagłówkami.

**Pipelining** wysyła kilka żądań przed odebraniem odpowiedzi i zachowuje
kolejność odpowiedzi. Ma wady: blokowanie HOL, trudne ponowienie nieudanych
nie-idempotentnych żądań i różne implementacje proxy, dlatego praktycznie
jest rzadko używany.

