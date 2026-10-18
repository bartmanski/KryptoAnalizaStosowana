# Zadanie 13

Zaszyfrowany stały znacznik pozwala szybko sprawdzić klucz, ale ujawnia znany plaintext i może tworzyć oracle. Hash klucza można obliczyć przed deszyfrowaniem i nie wymaga znanego plaintextu, lecz wymaga dodatkowego pola oraz soli.

Jeśli dopuszczalne prawdopodobieństwo fałszywej akceptacji wynosi $2^{-t}$, znacznik powinien mieć co najmniej $t$ bitów. Typowym wyborem jest 128 bitów. Żadna metoda sama w sobie nie zastępuje uwierzytelnienia szyfrogramu.

Uruchom: `python zadanie13.py`.