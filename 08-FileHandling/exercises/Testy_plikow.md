# 4.6. Testy trzech plików tekstowych z Internetu

Pobrano trzy pliki TXT z RFC Editor. Zachowano ich pełną treść i informacje o autorach. Kopie są w folderze test_texts.

Program liczy linie w pętli po pliku, znaki wraz ze spacjami i końcami linii oraz słowa oddzielone białymi znakami. Końce linii są normalizowane podczas odczytu tekstowego. Znaki sterujące przewijania strony wewnątrz dokumentów RFC nie rozpoczynają nowego wiersza dla tej metody liczenia.

| Plik | Linie | Znaki | Słowa | Źródło |
|---|---:|---:|---:|---|
| `rfc1855.txt` | 1179 | 46185 | 6470 | [RFC 1855](https://www.rfc-editor.org/rfc/rfc1855.txt) |
| `rfc20.txt` | 507 | 18504 | 2603 | [RFC 20](https://www.rfc-editor.org/rfc/rfc20.txt) |
| `rfc2606.txt` | 283 | 8008 | 1082 | [RFC 2606](https://www.rfc-editor.org/rfc/rfc2606.txt) |

Uruchom `py zad_4_6.py` i podaj kolejno test_texts/rfc20.txt, test_texts/rfc1855.txt i test_texts/rfc2606.txt. Na macOS lub Linux użyj python3 zamiast py.
