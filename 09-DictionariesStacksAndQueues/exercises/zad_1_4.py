from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    person = {'name': 'Marek', 'surname': 'Banach', 'age': 25, 'hobby': ['swimming', 'excursions'], 'married': True, 'phone': {'landline': '123444321', 'mobile': '777888999'}}
    for key, value in person.items():
        print(f"{key}: {type(value).__name__}")
    print("Name:", person["name"])
    print("Hobby:", person["hobby"])
    print("Original:", person)
    person["surname"] = "Nowak"
    person["married"] = not person["married"]
    person["gender"] = "male"
    person["hobby"].append("bicycle")
    person["phone"]["work"] = "313131444"
    for key, value in person.items():
        print(f"{key}: {value}")
