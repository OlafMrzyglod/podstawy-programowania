import math
import matplotlib.pyplot as plt


def draw_chart():
    angles = list(range(361))
    values = [math.sin(math.radians(angle)) for angle in angles]
    plt.figure()
    plt.plot(angles, values)
    plt.xticks([0, 90, 180, 270, 360])
    plt.xlabel("Angle (degrees)")
    plt.ylabel("sin(x)")
    plt.title("y = sin(x)")
    plt.grid(True)
    plt.tight_layout()

if __name__ == "__main__":
    draw_chart()
    plt.show()
