from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    contacts_A = {"john@example.com", "alice@example.com", "bob@example.com"}
    contacts_B = {"bob@example.com", "michael@example.com", "sara@example.com"}
    merged_contacts = contacts_A | contacts_B
    print("Merged contacts:", merged_contacts)
