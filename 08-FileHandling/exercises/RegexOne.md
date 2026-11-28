# 3.2. Rozwiązania ćwiczeń RegexOne

Wzorce można wkleić w odpowiednie pola na stronie kursu. Sprawdzono dopasowania i grupy przechwytujące dla wszystkich przykładów z 24 ćwiczeń (16 lekcji, wliczając 1½, oraz 8 problemów dodatkowych). Strony końcowe kursu są stronami informacyjnymi. Wzorce są także zgodne z modułem re w Pythonie.

| Ćwiczenie | Wzorzec |
|---|---|
| [Lekcja — introduction_abcs](https://regexone.com/lesson/introduction_abcs) | `abc` |
| [Lekcja — letters_and_digits](https://regexone.com/lesson/letters_and_digits) | `\d+` |
| [Lekcja — wildcards_dot](https://regexone.com/lesson/wildcards_dot) | `...\.` |
| [Lekcja — matching_characters](https://regexone.com/lesson/matching_characters) | `[cmf]an` |
| [Lekcja — excluding_characters](https://regexone.com/lesson/excluding_characters) | `[^b]og` |
| [Lekcja — character_ranges](https://regexone.com/lesson/character_ranges) | `[A-C][n-p][a-c]` |
| [Lekcja — repeating_characters](https://regexone.com/lesson/repeating_characters) | `waz{3,5}up` |
| [Lekcja — kleene_operators](https://regexone.com/lesson/kleene_operators) | `aa+b*c+` |
| [Lekcja — optional_characters](https://regexone.com/lesson/optional_characters) | `\d+ files? found\?` |
| [Lekcja — whitespaces](https://regexone.com/lesson/whitespaces) | `\d\.\s+abc` |
| [Lekcja — line_beginning_end](https://regexone.com/lesson/line_beginning_end) | `^Mission: successful$` |
| [Lekcja — capturing_groups](https://regexone.com/lesson/capturing_groups) | `^(file.+)\.pdf$` |
| [Lekcja — nested_groups](https://regexone.com/lesson/nested_groups) | `(\w+ (\d{4}))` |
| [Lekcja — more_groups](https://regexone.com/lesson/more_groups) | `(\d+)x(\d+)` |
| [Lekcja — conditionals](https://regexone.com/lesson/conditionals) | `I love (?:cats\|dogs)` |
| [Lekcja — misc_meta_characters](https://regexone.com/lesson/misc_meta_characters) | `.+` |
| [Problem — matching_decimal_numbers](https://regexone.com/problem/matching_decimal_numbers) | `^-?\d+(?:,\d{3})*(?:\.\d+)?(?:e[+-]?\d+)?$` |
| [Problem — matching_phone_numbers](https://regexone.com/problem/matching_phone_numbers) | `^(?:1[ -]?)?\(?(\d{3})\)?[ -]?\d{3}[ -]?\d{4}$` |
| [Problem — matching_emails](https://regexone.com/problem/matching_emails) | `^([\w.]+)` |
| [Problem — matching_html](https://regexone.com/problem/matching_html) | `^<([A-Za-z][A-Za-z0-9]*)\b` |
| [Problem — matching_filenames](https://regexone.com/problem/matching_filenames) | `^(\w+)\.(jpg\|png\|gif)$` |
| [Problem — trimming_whitespace](https://regexone.com/problem/trimming_whitespace) | `^\s*(.*?)\s*$` |
| [Problem — extracting_log_data](https://regexone.com/problem/extracting_log_data) | `(\w+)\(([\w.]+):(\d+)\)` |
| [Problem — extracting_url_data](https://regexone.com/problem/extracting_url_data) | `^(\w+)://([\w.-]+)(?::(\d+))?` |

W problemie dotyczącym białych znaków użyto niechciwego `.*?`, aby końcowe spacje nie wchodziły do grupy. W problemie URL nawias grupujący port jest nieprzechwytujący. Wynikiem są trzy grupy: protokół, host i opcjonalny port.

Wzorce rozwiązują konkretne ćwiczenia kursu. Skrypt zad_3_3.py zawiera dodatkowo wzorce do tekstu Alice/John/Mike z załączonego zadania.
