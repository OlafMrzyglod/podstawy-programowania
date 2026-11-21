def f(dice):
    if not dice or any(char not in "123456" for char in dice):
        raise ValueError("Enter at least one dice result from 1 to 6")
    previous = ""
    run_length = 0
    best_length = 0
    best_face = dice[0]
    for face in dice:
        if face == previous:
            run_length += 1
        else:
            run_length = 1
        if run_length > best_length:
            best_length = run_length
            best_face = face
        previous = face
    return int(best_face)

if __name__ == "__main__":
    print(f("5233165554211"))
    print(f("2133"))
