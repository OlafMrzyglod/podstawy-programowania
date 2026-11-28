from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    winter_semester = {'math': 60, 'programming': 30, 'history': 15}
    print(f"The total number of hours in the winter semester is {sum(winter_semester.values())}")
