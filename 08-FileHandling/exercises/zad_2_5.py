from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def add_product(file_name, product_name):
    with open(file_name, "a", encoding="utf-8") as file:
        file.write(product_name + "\n")

if __name__ == "__main__":
    while True:
        product = input("Enter product name (0 stops): ")
        if product == "0":
            break
        add_product(BASE_DIR / "shopping_list.txt", product)
