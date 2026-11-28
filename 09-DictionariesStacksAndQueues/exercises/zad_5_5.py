from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def word_counts(paragraph):
    counts = {}
    for word in paragraph.split():
        counts[word] = counts.get(word, 0) + 1
    return counts

if __name__ == "__main__":
    paragraph = "cat dog mouse cat rat cat mouse"
    for word, count in word_counts(paragraph).items():
        print(f"{word}: {count}")
