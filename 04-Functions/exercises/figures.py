import turtle

# One shared turtle, initialized by the drawing program.
pen = None


def draw_square(length):
    for _ in range(4):
        pen.forward(length)
        pen.right(90)


def draw_trangle(length):
    # An equilateral triangle is also isosceles.
    for _ in range(3):
        pen.forward(length)
        pen.left(120)


def draw_rectangle(length_a, length_b):
    for _ in range(2):
        pen.forward(length_a)
        pen.right(90)
        pen.forward(length_b)
        pen.right(90)
