def f(detector):
    people = 0
    for sign in detector:
        if sign == "+":
            people += 1
        elif sign == "-":
            people -= 1
        else:
            raise ValueError("Detector must contain only + and -")
        if people >= 3:
            return True
    return False

if __name__ == "__main__":
    for detector in ("+-+++-+---", "+-+-+-+-", "+-++-+--", "+-++-++-+---"):
        print(f'f("{detector}") = {f(detector)}')
