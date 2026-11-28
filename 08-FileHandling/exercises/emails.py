from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import re


def _read_email():
    with open(BASE_DIR / "email.txt", "r", encoding="utf-8") as file:
        return file.read()


def _header(name, text):
    headers = re.split(r"\r?\n\r?\n", text, maxsplit=1)[0]
    headers = re.sub(r"\r?\n[ \t]+", " ", headers)
    match = re.search(rf"^{name}:[ \t]*(.*)$", headers, re.MULTILINE | re.IGNORECASE)
    return match.group(1).strip() if match else ""


def _address(header):
    match = re.search(r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9.-]+", header)
    return match.group(0) if match else ""


def email_sender():
    return _address(_header("From", _read_email()))


def email_recipient():
    return _address(_header("To", _read_email()))


def email_subject():
    return _header("Subject", _read_email())


def email_body():
    parts = re.split(r"\r?\n\r?\n", _read_email(), maxsplit=1)
    return parts[1] if len(parts) == 2 else ""
