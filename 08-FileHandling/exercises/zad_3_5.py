from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import re


def valid_credentials(username, password):
    username_match = re.fullmatch(r"[a-z]{6,}", username)
    password_match = re.fullmatch(r"[A-Za-z0-9_]{8,}", password)
    return username_match is not None and password_match is not None

if __name__ == "__main__":
    username = input("Username: ")
    password = input("Password: ")
    if valid_credentials(username, password):
        print("Username and password meet the requirements")
    else:
        print("Incorrect username or password format")
