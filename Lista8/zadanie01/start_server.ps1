$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$base = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $base

if (-not (Test-Path uk.crt) -or -not (Test-Path uk.key)) {
    throw "Brak uk.crt lub uk.key. Najpierw uruchom setup.ps1."
}

py app.py
