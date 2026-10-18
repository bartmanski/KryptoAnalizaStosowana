# Zadanie 1

Wybrana biblioteka: **PyCryptodome**. Udostępnia AES, tryby pracy oraz bezpieczne źródło losowości. Instalacja: `python -m pip install pycryptodome`.

W AES-CBC-plain szyfrowanie ma postać:

$$c_1=E_K(IV\oplus p_1),\qquad c_i=E_K(c_{i-1}\oplus p_i).$$

Deszyfrowanie pierwszego bloku to $p_1=D_K(c_1)\oplus IV$, a kolejnych $p_i=D_K(c_i)\oplus c_{i-1}$. Padding `0x00` nie jest PKCS#7 i uniemożliwia przechowywanie tekstu kończącego się bajtem zero. Skrypt wykonuje deszyfrowanie podanego szyfrogramu.

Uruchom: `python zadanie01.py`.