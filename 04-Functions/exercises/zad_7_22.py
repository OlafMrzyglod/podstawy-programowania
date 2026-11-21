def f(name):
    result = ""
    for word in name.split():
        result += word[0]
    return result

if __name__ == "__main__":
    for name in ("Internet of Things", "For Your Information", "Python"):
        print(f'f("{name}") = {f(name)}')
