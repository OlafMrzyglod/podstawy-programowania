from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    prices = {'milk': 1.49, 'butter': 2.09, 'juice': 1.19, 'bread': 1.99}
    cart = {'juice': 3, 'bread': 1, 'milk': 2}
    total = 0
    for product, quantity in cart.items():
        total += prices[product] * quantity
    print(f"Total cart cost: {total:.2f}")
