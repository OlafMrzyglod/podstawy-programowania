import turtle
import figures


def main():
    window = turtle.Screen()
    window.bgcolor("lightgreen")
    figures.pen = turtle.Turtle()
    figures.pen.speed(5)
    figures.draw_square(100)
    figures.pen.hideturtle()
    window.mainloop()


if __name__ == "__main__":
    main()
