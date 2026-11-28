import re

PATTERNS = {'lesson/introduction_abcs': 'abc', 'lesson/letters_and_digits': '\\d+', 'lesson/wildcards_dot': '...\\.', 'lesson/matching_characters': '[cmf]an', 'lesson/excluding_characters': '[^b]og', 'lesson/character_ranges': '[A-C][n-p][a-c]', 'lesson/repeating_characters': 'waz{3,5}up', 'lesson/kleene_operators': 'aa+b*c+', 'lesson/optional_characters': '\\d+ files? found\\?', 'lesson/whitespaces': '\\d\\.\\s+abc', 'lesson/line_beginning_end': '^Mission: successful$', 'lesson/capturing_groups': '^(file.+)\\.pdf$', 'lesson/nested_groups': '(\\w+ (\\d{4}))', 'lesson/more_groups': '(\\d+)x(\\d+)', 'lesson/conditionals': 'I love (?:cats|dogs)', 'lesson/misc_meta_characters': '.+', 'problem/matching_decimal_numbers': '^-?\\d+(?:,\\d{3})*(?:\\.\\d+)?(?:e[+-]?\\d+)?$', 'problem/matching_phone_numbers': '^(?:1[ -]?)?\\(?(\\d{3})\\)?[ -]?\\d{3}[ -]?\\d{4}$', 'problem/matching_emails': '^([\\w.]+)', 'problem/matching_html': '^<([A-Za-z][A-Za-z0-9]*)\\b', 'problem/matching_filenames': '^(\\w+)\\.(jpg|png|gif)$', 'problem/trimming_whitespace': '^\\s*(.*?)\\s*$', 'problem/extracting_log_data': '(\\w+)\\(([\\w.]+):(\\d+)\\)', 'problem/extracting_url_data': '^(\\w+)://([\\w.-]+)(?::(\\d+))?'}

if __name__ == "__main__":
    for lesson, pattern in PATTERNS.items():
        print(f"{lesson}: {pattern}")
