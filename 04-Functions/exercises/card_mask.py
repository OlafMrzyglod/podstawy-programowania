def hide(card_number):
    if len(card_number) != 16 or not card_number.isascii() or not card_number.isdigit():
        raise ValueError("Card number must consist of exactly 16 digits")
    return card_number[:2] + "*" * 10 + card_number[-4:]
