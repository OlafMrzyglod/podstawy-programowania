from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json
import os
import tempfile


def record_vote(person_name, file_name):
    person_name = person_name.strip()
    if not person_name:
        raise ValueError("Name must not be empty")
    file_name = Path(file_name)
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            votes = json.load(file)
    except FileNotFoundError:
        votes = {}
    if not isinstance(votes, dict) or any(type(count) is not int or count < 0 for count in votes.values()):
        raise ValueError("Invalid voting data")
    votes[person_name] = votes.get(person_name, 0) + 1
    temporary_name = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=file_name.parent,
                                         delete=False, suffix=".tmp") as file:
            temporary_name = file.name
            json.dump(votes, file, ensure_ascii=False, indent=4)
        os.replace(temporary_name, file_name)
    finally:
        if temporary_name is not None and os.path.exists(temporary_name):
            os.unlink(temporary_name)
    return votes

if __name__ == "__main__":
    person_name = input("Name of the person you are voting for: ")
    try:
        votes = record_vote(person_name, BASE_DIR / "voting.json")
    except (ValueError, OSError) as error:
        print(f"Vote not saved: {error}")
    else:
        for name, count in votes.items():
            print(f"{name}: {count}")
