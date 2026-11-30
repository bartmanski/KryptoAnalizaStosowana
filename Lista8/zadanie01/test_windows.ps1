$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$base = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $base

Write-Host "1. Weryfikacja certyfikatu serwera:"
openssl verify -CAfile CN_CA.crt uk.crt

Write-Host "2. Dane certyfikatu CA:"
openssl x509 -in CN_CA.crt -noout -subject -issuer -dates

Write-Host "3. Dane i SAN certyfikatu serwera:"
openssl x509 -in uk.crt -noout -subject -issuer -dates -ext subjectAltName

Write-Host "4. Sprawdzenie klucza serwera:"
openssl pkey -in uk.key -check -noout

Write-Host "5. Test lancucha przez TLS:"
openssl s_client -connect www.crypto.example:443 `
  -servername www.crypto.example -CAfile CN_CA.crt
