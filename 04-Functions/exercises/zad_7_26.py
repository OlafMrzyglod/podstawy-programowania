def f(text):
    return "-".join(text)

if __name__ == "__main__":
    for text in ("University", "UE", "x", ""):
        print(f'f("{text}") = "{f(text)}"')
