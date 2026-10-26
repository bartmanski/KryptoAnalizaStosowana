# Zadanie 10

PostScript może zawierać kod wykonywany podczas renderowania. Dwa różne ciągi kolizyjne MD5 można umieścić w dwóch gałęziach dokumentu i użyć operatora `eq`/`ifelse`, aby wybór tekstu zależał od tego, czy wstawiono pierwszy czy drugi blok.

Do wykonania potrzebny jest zewnętrzny generator dwublokowych kolizji MD5, np. fastcoll lub HashClash, z prefiksem wyrównanym do granicy 64 bajtów. Należy uważać na nawias zamykający w literałach PostScript.

Skrypt dokumentuje konstrukcję i wymagania, ale nie dołącza wygenerowanego bloku kolizji.