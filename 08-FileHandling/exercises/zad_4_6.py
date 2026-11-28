from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def file_statistics(file_name):
    line_count = 0
    character_count = 0
    word_count = 0
    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:
            line_count += 1
            character_count += len(line)
            word_count += len(line.split())
    return line_count, character_count, word_count

if __name__ == "__main__":
    file_name = input("File name: ")
    path = Path(file_name)
    if not path.is_absolute():
        path = BASE_DIR / path
    try:
        lines, characters, words = file_statistics(path)
    except FileNotFoundError:
        print("File does not exist")
    except UnicodeDecodeError:
        print("The file is not valid UTF-8 text")
    except OSError as error:
        print(f"Cannot read file: {error}")
    else:
        print("Number of lines:", lines)
        print("Number of characters:", characters)
        print("Number of words:", words)
