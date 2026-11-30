# Zadanie 2 - TLS proxy

## Oficjalne źródła

- [SSLproxy - GitHub](https://github.com/sonertari/SSLproxy)
- [mitmproxy](https://mitmproxy.org/)
- [mitmproxy na Kali](https://www.kali.org/tools/mitmproxy/)
- [Charles Proxy](https://www.charlesproxy.com/)
- [sslproxy w FreeBSD](https://www.freshports.org/security/sslproxy/)

TLS proxy, np. mitmproxy, działa jako pośrednik w połączeniu TLS. Chrome
łączy się z proxy i otrzymuje certyfikat podpisany przez tymczasowe CA proxy.
Proxy musi następnie nawiązać osobne połączenie TLS do serwera docelowego i
rozszyfrować/ponownie zaszyfrować dane. Bez zaufania certyfikatowi proxy
Chrome powinien zatrzymać połączenie jako ostrzeżenie.

## Instalacja mitmproxy na Windows

```bash
py -m pip install --user mitmproxy
py -m mitmproxy
```

Można też zainstalować oficjalny instalator Windows albo winget:

```powershell
winget install --id mitmproxy.mitmproxy
mitmproxy
```

Do proxy należy skonfigurować ustawienia sieciowe Windows lub Chrome,
np. dla mitmproxy na porcie 8080:

```text
127.0.0.1:8080
```

W Chrome wybierz:

`Ustawienia -> System -> Otwórz ustawienia serwera proxy komputera`.
W Windows `Internet Properties -> Connections -> LAN settings` wpisz
`127.0.0.1:8080`.

Można też uruchomić osobny profil:

```powershell
& "$env:ProgramFiles\Google\Chrome\Application\chrome.exe" `
  --user-data-dir="$env:TEMP\chrome-mitm-demo" `
  --proxy-server="127.0.0.1:8080"
```

Po pierwszym uruchomieniu CA mitmproxy znajdzie się między innymi w:

```text
%USERPROFILE%\Desktop\mitmproxy-ca-cert.pem
%USERPROFILE%\.mitmproxy\mitmproxy-ca-cert.pem
```

W praktycznej instalacji certyfikat może być wyświetlany przez adres
`http://mitm.it` po skonfigurowaniu przeglądarki na proxy.
Importuj go do systemowego magazynu Windows lub do Chrome przez
`chrome://settings/certificates -> Authorities -> Import`. Po ćwiczeniu usuń
tymczasowy profil i usunięte CA z magazynu.

Certyfikat CA mitmproxy zostaje utworzony po pierwszym uruchomieniu, zwykle
pod `~/.mitmproxy/mitmproxy-ca-cert.pem`. Jest to tymczasowy, własny CA:
instaluj go tylko w środowisku laboratoryjnym i usuwaj po ćwiczeniu.

## Diagnostyczne obserwowanie

Po uruchomieniu mitmproxy i wpisaniu przez Chrome adresu HTTPS narzędzie
pokazuje żądanie i odpowiedź, nagłówki, kody HTTP i — w trybie HTTP — treść.
Przy wielu połączeniach różnych serwerów można obserwować telemetrię,
żądania konfiguracji i pozyskiwanie zasobów wysyłane przez Chrome.
Nie można interpretować
przesłanych danych jako jawnego dostępu bez zgody właściciela systemu.

**Zastosowania:** badanie błędów TLS/API, analiza nagłówków, retry,
cache i przekierowań, a także tworzenie testowego środowiska klient-serwer.

**Zastrzeżenia:** TLS proxy nie łamie kryptografii po stronie, tylko tworzy
dwa osobne łańcuchy TLS. W systemach z pinningiem certyfikatu, HSTS lub
protokolami end-to-end może zostać zablokowane. Nie należy używać go do
nasłuchiwania cudzych sieci ani przechwytywania danych bez upoważnienia.

