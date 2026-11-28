from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def read_from_file(name):
    with open(name, "r", encoding="utf-8") as file:
        return file.read()

if __name__ == "__main__":
    file_content = read_from_file(BASE_DIR / "countries.txt")
    file_lines = file_content.splitlines()
    for line in sorted(file_lines):
        print(line)
