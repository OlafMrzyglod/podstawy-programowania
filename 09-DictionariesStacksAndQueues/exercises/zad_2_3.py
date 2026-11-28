from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    all_students = {"Alice", "John", "Sara", "Bob"}
    attended_students = {"Alice", "Bob"}
    absent_students = all_students - attended_students
    print(absent_students)
