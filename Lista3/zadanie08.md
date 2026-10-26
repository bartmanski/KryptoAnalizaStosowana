# Zadanie 8 - SHA-1 is Shambles

Zwykła kolizja pozwala atakującemu wybrać oba dokumenty od początku. W chosen-prefix collision dwa prefiksy $P$ i $P'$ są już ustalone, a dopiero później dobiera się bloki $S$ i $S'$ tak, aby:

$$SHA1(P\mathbin\|S)=SHA1(P'\mathbin\|S').$$

To jest silniejszy i bardziej praktyczny scenariusz, bo pierwszy dokument może wyglądać jak poprawny certyfikat, a drugi może zawierać inną tożsamość lub inne uprawnienia.

W OpenPGP atakujący może próbować wykorzystać struktury certyfikacji klucza: jedna wersja danych wygląda wiarygodnie, a druga prowadzi do klucza kontrolowanego przez atakującego. Nie jest to automatyczne sfałszowanie każdego podpisu, ponieważ trzeba spełnić wymagania formatu oraz przygotować kosztowną kolizję.

Obrona jest jednoznaczna: odrzucić SHA-1, używać SHA-256 lub SHA-3, sprawdzać pełne fingerprinty i aktualizować oprogramowanie. Atak na konkretny klucz wymaga oryginalnego narzędzia badawczego oraz kosztownych obliczeń, więc skrypt zawiera tylko opis.