from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    seven_wonders = ["Great Wall of China", "Petra", "Christ the Redeemer",
                     "Machu Picchu", "Chichen Itza", "Roman Colosseum", "Taj Mahal"]
    with open(BASE_DIR / "seven_wonders.txt", "w", encoding="utf-8") as file:
        for item in sorted(seven_wonders):
            file.write(item + "\n")
    print("Saved seven_wonders.txt")
