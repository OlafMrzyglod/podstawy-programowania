from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    basic_data = {'name': 'Barbara', 'age': 21}
    advanced_data = {'status': 'student', 'married': False, 'interest': ['reading', 'swimming']}
    person = basic_data.copy()
    person.update(advanced_data)
    for key, value in person.items():
        print(f"{key}: {value}")
