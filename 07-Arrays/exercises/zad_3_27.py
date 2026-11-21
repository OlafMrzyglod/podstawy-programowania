import matplotlib.pyplot as plt


def draw_chart():
    x = []
    y = []
    for number in range(-100, 101):
        x.append(number)
    for number in x:
        y.append(number ** 2 - 3)
    plt.figure()
    plt.plot(x, y)
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("f(x) = x² - 3")
    plt.grid(True)
    plt.tight_layout()

if __name__ == "__main__":
    draw_chart()
    plt.show()
