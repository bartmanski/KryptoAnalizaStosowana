# Mała entropia wiadomości

RSA bez paddingu jest deterministyczne. Jeśli znamy większość wiadomości i
nieznana część ma mały zbiór możliwości, sprawdzamy każdą kandydaturę:

```text
cand = UTF8(prefix + liczba)
cand^e mod n == c
```

Wtedy trafiona kandydatura jest wiadomością. W kodzie sprawdzam liczby od
`0` do `999` dla podanego zdania. To nie jest łamanie matematycznej
trudności RSA, tylko wykorzystanie niskiej entropii i braku losowego
paddingu. Właśnie dlatego w praktycznym RSA stosuje się np. OAEP.
