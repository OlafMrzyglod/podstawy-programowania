from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    student = {"name": "John", "age": 22, "major": "Computer Science"}
    print(student["name"])
    student["grade"] = "A"
    student["age"] = 23
    del student["major"]
    print(student)
    fruits = {"apple": 3, "banana": 5, "orange": 2}
    for key in fruits:
        print(key)
    for value in fruits.values():
        print(value)
    for key, value in fruits.items():
        print(f"The count of {key} is {value}")
    person = {"name": "Alice", "age": 30}
    print("Name is present in the dictionary." if "name" in person else "Name is not present.")
