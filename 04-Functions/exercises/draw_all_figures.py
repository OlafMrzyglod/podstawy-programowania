import turtle
import figures


def main():
    window = turtle.Screen()
    window.setup(900, 650)
    window.bgcolor("lightgreen")
    pen = turtle.Turtle()
    pen.speed(5)
    figures.pen = pen
    for x, y in ((-330, 180), (-330, -80)):
        pen.penup()
        pen.goto(x, y)
        pen.setheading(0)
        pen.pendown()
        figures.draw_square(100)
    for x, y in ((-60, 100), (-60, -160)):
        pen.penup()
        pen.goto(x, y)
        pen.setheading(0)
        pen.pendown()
        figures.draw_trangle(100)
    for x, y in ((200, 180), (200, -80)):
        pen.penup()
        pen.goto(x, y)
        pen.setheading(0)
        pen.pendown()
        figures.draw_rectangle(140, 80)
    pen.hideturtle()
    window.mainloop()


if __name__ == "__main__":
    main()
