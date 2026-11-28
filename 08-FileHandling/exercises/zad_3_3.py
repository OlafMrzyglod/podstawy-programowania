from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import re

TEXT = 'Alice was born on March 12, 1992. Her brother, John, was born on June 5, 1988. They have a mutual friend named Mike, whose phone number is 555-123-4567. In their hometown, which has a population of 1,234 or 1,235 people, a holiday festival is held every year on December 25. Alice works in an office with 30 employees. Her phone number is 555-765-4321.'
PATTERNS = {'Dates': '\\b(?:January|February|March|April|May|June|July|August|September|October|November|December) [0-9]{1,2}, [0-9]{4}\\b', 'Phone numbers': '\\b[0-9]{3}-[0-9]{3}-[0-9]{4}\\b', 'Thousands separators': '\\b[0-9]{1,3}(?:,[0-9]{3})+\\b', 'Capitalized words': '\\b[A-Z][a-z]+\\b', 'Names in this sample': '\\b(?:Alice|John|Mike)\\b', 'Whole numbers': '(?<![\\w-])(?<![0-9],)[0-9]+(?![\\w-])(?!,[0-9])'}

if __name__ == "__main__":
    for label, pattern in PATTERNS.items():
        print(f"{label}: {re.findall(pattern, TEXT)}")
