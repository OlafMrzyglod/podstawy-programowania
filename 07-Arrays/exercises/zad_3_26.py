import matplotlib.pyplot as plt


def draw_chart():
    xpoints = [1, 8]
    ypoints = [3, 10]
    plt.figure()
    plt.plot(xpoints, ypoints, marker="o")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Line from (1, 3) to (8, 10)")
    plt.grid(True)
    plt.tight_layout()

if __name__ == "__main__":
    draw_chart()
    plt.show()
