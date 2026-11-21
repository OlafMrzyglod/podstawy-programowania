def f(palindrome):
    return palindrome == palindrome[::-1]
if __name__ == "__main__":
    for text in ("radar", "12-11-21", "book"):
        print(f'f("{text}") = {f(text)}')
