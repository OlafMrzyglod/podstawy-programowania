def f(password):
    return len(password) >= 6 and len(set(password)) == len(password)

if __name__ == "__main__":
    for password in ("ax15", "book123", "A2water3", "qwerty", ""):
        print(f'f("{password}") = {f(password)}')
