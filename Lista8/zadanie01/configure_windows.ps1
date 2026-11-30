$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$hosts = "$env:SystemRoot\System32\drivers\etc\hosts"
$entry = "127.0.0.1 www.crypto.example"

$hostsText = Get-Content -Raw -Path $hosts
if (-not ($hostsText -match "(?m)^127\.0\.0\.1\s+www\.crypto\.example\s*$")) {
    Add-Content -Path $hosts -Value "`r`n$entry"
    Write-Host "Dodano www.crypto.example do hosts."
} else {
    Write-Host "Wpis www.crypto.example jest już obecny."
}

$cert = Join-Path $base "CN_CA.crt"
if (-not (Test-Path $cert)) {
    throw "Brak CN_CA.crt. Najpierw uruchom setup.ps1."
}

Import-Certificate -FilePath $cert -CertStoreLocation Cert:\LocalMachine\Root | Out-Null
Write-Host "Dodano CN_CA.crt do magazynu certyfikatów komputera."
