from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    emails = ["john@example.com", "jane@example.com", "john@example.com", "alex@example.com"]
    unique_emails = set(emails)
    print(unique_emails)
