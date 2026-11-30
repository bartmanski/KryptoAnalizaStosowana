$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$base = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $base

if (-not (Get-Command openssl -ErrorAction SilentlyContinue)) {
    throw "OpenSSL nie jest dostępne w PATH."
}

New-Item -ItemType File -Path .rnd -Force | Out-Null

$passphrase = Read-Host "Podaj haslo ochronne klucza prywatnego CA" -AsSecureString
$ptr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($passphrase)
$plainPassphrase = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($ptr)
[Runtime.InteropServices.Marshal]::ZeroFreeBSTR($ptr)
$env:CA_PASSPHRASE = $plainPassphrase

Write-Host "[1/5] Generowanie klucza RSA 4096-bitowego dla CA z szyfrowaniem AES-256..."
openssl genpkey -algorithm RSA -aes-256-cbc -pass env:CA_PASSPHRASE `
  -pkeyopt rsa_keygen_bits:4096 -out CN_CA.key

Write-Host "[2/5] Generowanie samoistnie podpisanego certyfikatu CA..."
openssl req -new -x509 -config ca.conf -key CN_CA.key `
  -passin env:CA_PASSPHRASE -sha256 -days 3650 -out CN_CA.crt

Write-Host "[3/5] Generowanie klucza serwera RSA 4096-bitowego..."
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:4096 -out uk.key

Write-Host "[4/5] Generowanie CSR..."
openssl req -new -config server.conf -key uk.key -out uk.csr

Write-Host "[5/5] Podpisanie certyfikatu serwera..."
openssl x509 -req -in uk.csr -CA CN_CA.crt -CAkey CN_CA.key `
  -passin env:CA_PASSPHRASE -CAcreateserial -sha256 -days 365 `
  -extfile server.ext -out uk.crt

$env:CA_PASSPHRASE = $null
Remove-Item Env:CA_PASSPHRASE -ErrorAction SilentlyContinue

openssl verify -CAfile CN_CA.crt uk.crt
openssl x509 -in uk.crt -noout -subject -issuer -dates -ext subjectAltName
openssl pkey -in CN_CA.key -passin env:CA_PASSPHRASE -check -noout
openssl pkey -in uk.key -check -noout
openssl req -verify -text -noout -in uk.csr
