# Zadanie 14

ECB zachowuje równość bloków: identyczne bloki plaintextu mają identyczne bloki szyfrogramu. Ujawnia to strukturę danych i może pozwolić rozpoznać fragmenty wiadomości.

Blowfish ma blok 64-bitowy, więc granica urodzinowa pojawia się około $2^{32}$ bloków. Dla krótkich, niezależnych haseł wyciek wzorów może być mniejszy, ale ECB nadal nie zapewnia integralności.

Analiza CVE-2013-7252 powinna zawierać wersję KWallet, podatną funkcję, źródło danych, wpływ i poprawkę na podstawie archiwalnego kodu oraz bazy NVD/MITRE. Skrypt pokazuje podstawowy wyciek ECB.

Uruchom: `python zadanie14.py`.