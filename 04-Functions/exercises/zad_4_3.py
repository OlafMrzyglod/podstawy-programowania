import math


def triangle_area(a, b, c):
    if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a:
        raise ValueError("The sides must form a triangle")
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))

if __name__ == "__main__":
    a = float(input("Side a: "))
    b = float(input("Side b: "))
    c = float(input("Side c: "))
    print(f"The area of a triangle with sides {a:g}, {b:g}, {c:g} is {triangle_area(a, b, c):g}")
    for sides in ((3, 4, 5), (5, 12, 13), (7, 24, 25)):
        print(f"Sides {sides}: area = {triangle_area(*sides):g}")
