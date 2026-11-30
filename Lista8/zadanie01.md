# Zadanie 1 - własne CA i serwer TLS na Windows

## Oficjalne źródła

- [Dokumentacja OpenSSL](https://docs.openssl.org/)
- [OpenSSL `req`](https://docs.openssl.org/3.4/man1/openssl-req/)
- [OpenSSL `x509`](https://docs.openssl.org/3.4/man1/openssl-x509/)
- [OpenSSL `genpkey`](https://docs.openssl.org/3.4/man1/openssl-genpkey/)
- [Dokumentacja Windows CertReq i certutil](https://learn.microsoft.com/windows-server/administration/windows-commands/certutil)
- [Dokumentacja wget](https://www.gnu.org/software/wget/manual/wget.html)
- [Chrome certificate and PKI documentation](https://support.google.com/chrome/a/answer/3147038)

## Klucz CA

Program [setup.ps1](zadanie01/setup.ps1) generuje klucz poleceniem:

```powershell
openssl genpkey `
  -algorithm RSA `
  -aes-256-cbc `
  -pass env:CA_PASSPHRASE `
  -pkeyopt rsa_keygen_bits:4096 `
  -out CN_CA.key
```

- `-algorithm RSA` wybiera RSA;
- `-aes-256-cbc` szyfruje plik prywatnego klucza AES-256-CBC;
- `-pass env:CA_PASSPHRASE` pobiera hasło ze zmiennej środowiskowej;
- `rsa_keygen_bits:4096` tworzy klucz 4096-bitowy;
- `-out CN_CA.key` zapisuje klucz.

## Konfiguracja CA

Plik [ca.conf](zadanie01/ca.conf) zawiera sekcję `[req]`, dane DN i
rozszerzenia CA:

- `RANDFILE` wskazuje plik losowości;
- `default_bits = 4096` ustawia domyślną długość klucza;
- `default_keyfile = CN_CA.key` ustala nazwę klucza;
- `default_md = sha256` ustala algorytm skrótu;
- `days = 3650` ustala dziesięcioletnią ważność;
- `distinguished_name = dn` wskazuje dane podmiotu;
- `utf8 = yes` interpretuje tekst jako UTF-8;
- `prompt = no` wyłącza pytania interaktywne;
- `countryName`, `stateOrProvinceName`, `localityName`,
  `organizationName`, `organizationalUnitName`, `commonName`,
  `emailAddress` tworzą dane notariusza;
- `basicConstraints = critical,CA:true` określa rolę CA;
- `keyUsage = critical,keyCertSign,cRLSign` ogranicza klucz do podpisów CA.

Certyfikat powstaje poleceniem:

```powershell
openssl req -new -x509 -config ca.conf -key CN_CA.key `
  -passin env:CA_PASSPHRASE -sha256 -days 3650 -out CN_CA.crt
```

## Klucz i CSR serwera

Wymagania są realizowane przez:

```powershell
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:4096 -out uk.key
openssl req -new -config server.conf -key uk.key -out uk.csr
```

Kontrola wygenerowanego CSR:

```powershell
openssl req -verify -text -noout -in uk.csr
openssl pkey -in uk.key -check -noout
openssl pkey -in CN_CA.key -passin env:CA_PASSPHRASE -check -noout
```

Konfiguracja [server.conf](zadanie01/server.conf) zawiera:

- 4096-bitowy klucz i rok ważności;
- dane firmy `Usługi Kryptograficzne Sp. z o.o.`;
- `CN = www.crypto.example`;
- `basicConstraints = critical,CA:false`;
- `keyUsage = critical,digitalSignature,keyEncipherment`;
- `subjectAltName = DNS:www.crypto.example`.

## Podpisanie certyfikatu

Plik [server.ext](zadanie01/server.ext) zawiera:

```text
authorityKeyIdentifier = keyid,issuer
basicConstraints = critical,CA:false
keyUsage = critical,digitalSignature,keyEncipherment
subjectAltName = @alt_names

[alt_names]
DNS.1 = www.crypto.example
```

Polecenie CA:

```powershell
openssl x509 -req -in uk.csr -CA CN_CA.crt -CAkey CN_CA.key `
  -passin env:CA_PASSPHRASE -CAcreateserial -sha256 -days 365 `
  -extfile server.ext -out uk.crt
```

## Serwer Flask

Uruchom jako Administrator:

```powershell
$hosts = "$env:SystemRoot\System32\drivers\etc\hosts"
Add-Content -Path $hosts -Value "127.0.0.1 www.crypto.example"
Set-Location "C:\Users\Bartosz Kebel\Desktop\KryptoAnalizaStosowana\Lista8\zadanie01"
py app.py
```

Plik [app.py](zadanie01/app.py) korzysta ze ścieżki folderu skryptu i
uruchamia HTTPS na `127.0.0.1:443`.

## Google Chrome na Windows

Chrome w Windows korzysta z systemowego magazynu certyfikatów. Po dodaniu
CA do `Cert:\CurrentUser\Root` lub do magazynu komputera Chrome powinien
rozpoznać certyfikat.

Dodatkowy widok certyfikatów jest dostępny pod adresem
`chrome://settings/certificates`:

1. wybierz zakładkę `Authorities`;
2. wybierz `Import`;
3. wskaż `CN_CA.crt`;
4. oznacz go jako zaufany dla certyfikatów WWW;
5. zamknij i ponownie uruchom wszystkie procesy Chrome.

Łańcuch certyfikatów sprawdza się przez ikonę obok adresu:
`Połączenie -> Certyfikat -> wyświetl łańcuch`.

## Zaufanie systemowe

Windows może korzystać z magazynów użytkownika i komputera:

```powershell
Import-Certificate -FilePath .\CN_CA.crt `
  -CertStoreLocation Cert:\CurrentUser\Root
```

```powershell
certutil -addstore -f Root .\CN_CA.crt
```

Druga komenda dodaje CA do magazynu komputera i wymaga Administratora.
W programach korzystających bezpośrednio z Windows API certyfikaty stają się
widoczne globalnie. Chrome używa magazynu Windows i po ponownym uruchomieniu
powinien wyświetlić łańcuch `CN_CA.crt -> www.crypto.example`.

## Weryfikacja bez globalnego zaufania

Przed importem certyfikatu globalnego polecenia powinny nadal zwracać błąd
nieznanego CA:

```powershell
curl.exe https://www.crypto.example/
wget.exe https://www.crypto.example/
```

Certyfikat można przekazać pojedynczemu poleceniu bez instalacji globalnej:

```powershell
wget.exe --ca-certificate="$PWD\CN_CA.crt" https://www.crypto.example/
curl.exe --cacert "$PWD\CN_CA.crt" https://www.crypto.example/
```

W wget można również utrzymać ustawienie lokalnie dla bieżącego użytkownika
w `$env:USERPROFILE\wgetrc`:

```text
ca_certificate = C:/pełna/ścieżka/do/Lista8/zadanie01/CN_CA.crt
```
