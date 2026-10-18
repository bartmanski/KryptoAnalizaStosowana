# Zadanie 12

Rozmiar sekretu nie określa bezpiecznego rozmiaru klucza. Klucz 64-bitowy ma tylko $2^{64}$ możliwości i może być przeszukiwany przez silnego przeciwnika.

CRC-32 wykrywa przypadkowe błędy, ale jest liniowy, publiczny i nie jest MAC-em. Przechowywanie CRC razem z plaintextem lub szyfrogramem nie zapewnia autentyczności. SHA-256 ogranicza kolizje przypadkowe, lecz jako hash bez klucza nadal nie uwierzytelnia danych.

Należy stosować AEAD, np. AES-GCM albo ChaCha20-Poly1305.

Uruchom: `python zadanie12.py`.