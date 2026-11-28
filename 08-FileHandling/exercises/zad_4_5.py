from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import emails

if __name__ == "__main__":
    print("Sender:", emails.email_sender())
    print("Recipient:", emails.email_recipient())
    print("Subject:", emails.email_subject())
    print("Body:")
    print(emails.email_body())
