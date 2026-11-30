# Kryptoanaliza stosowana 2026 - lista 8

Zestaw został przygotowany dla Windows. Zawiera rozwiązania i konfiguracje
OpenSSL, PowerShell, Flask, Google Chrome oraz linki do wszystkich źródeł z listy.

- [Zadanie 1](zadanie01.md) - własne CA i serwer HTTPS w Windows;
- [Zadanie 2](zadanie02.md) - TLS proxy na Windows;
- [Zadanie 3](zadanie03.md) - HTTP/1.1;
- [Zadanie 4](zadanie04.md) - HTTP/2 i SPDY;
- [Zadanie 5](zadanie05.md) - QUIC i HTTP/3;
- [Źródła](zrodla.md) - wszystkie oficjalne linki ze zadań.

## Zadanie 1 - szybkie uruchomienie

Uruchom PowerShell jako Administrator i przejdź do folderu listy:

```powershell
Set-Location "C:\Users\Bartosz Kebel\Desktop\KryptoAnalizaStosowana\Lista8\zadanie01"
py -m pip install flask
.\setup.ps1
```

Pełny automatyczny przebieg składa się z pięciu kroków:

1. `openssl genpkey` tworzy zaszyfrowany klucz CA;
2. `openssl req -x509` tworzy `CN_CA.crt`;
3. `openssl genpkey` tworzy 4096-bitowy klucz serwera;
4. `openssl req -new -config server.conf` tworzy `uk.csr`;
5. `openssl x509 -req -extfile server.ext` podpisuje certyfikat.

Po generacji można uruchomić:

```powershell
.\configure_windows.ps1
.\start_server.ps1
.\test_windows.ps1
```

`setup.ps1` tworzy `CN_CA.key`, `CN_CA.crt`, `uk.key`, `uk.csr` i `uk.crt`.
Klucz CA jest chroniony AES-256 i prosi o hasło. Klucz serwera ma 4096 bitów.

Dodaj nazwę serwera do hosts:

```powershell
$hosts = "$env:SystemRoot\System32\drivers\etc\hosts"
$entry = "127.0.0.1 www.crypto.example"
if (-not (Select-String -Path $hosts -Pattern ([regex]::Escape($entry)))) {
    Add-Content -Path $hosts -Value $entry
}
```

Uruchom serwer:

```powershell
Set-Location "C:\Users\Bartosz Kebel\Desktop\KryptoAnalizaStosowana\Lista8\zadanie01"
py app.py
```

Uruchom ponownie jako Administrator.

## Weryfikacja

```powershell
openssl verify -CAfile CN_CA.crt uk.crt
openssl x509 -in CN_CA.crt -noout -subject -issuer -dates
openssl x509 -in uk.crt -noout -subject -issuer -dates -ext subjectAltName
openssl s_client -connect www.crypto.example:443 -servername www.crypto.example -CAfile CN_CA.crt
```

## Zaufanie certyfikatu w Windows

Lokalny magazyn użytkownika:

```powershell
Import-Certificate -FilePath .\CN_CA.crt `
  -CertStoreLocation Cert:\CurrentUser\Root
```

Magazyn systemowy, wymagający Administratora:

```powershell
certutil -addstore -f Root .\CN_CA.crt
```

W Chrome certyfikat z magazynu Windows powinien być widoczny automatycznie.
Dodatkowo można sprawdzić `chrome://settings/certificates`, zakładka
`Authorities -> Import`.

## Wget na Windows

Jeżeli `wget.exe` nie używa Windows Certificate Store:

```powershell
wget.exe --ca-certificate="$PWD\CN_CA.crt" https://www.crypto.example/
```

Można też wpisać w `%USERPROFILE%\wgetrc`:

```text
ca_certificate = C:/pełna/ścieżka/do/CN_CA.crt
```
