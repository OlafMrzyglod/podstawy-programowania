from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def print_prices(prices):
    for name, price in prices.items():
        print(f"{name}: {price:.2f}")
    print(f"Total value: {sum(prices.values()):.2f}")

if __name__ == "__main__":
    price_list = {'T-shirt': 19.99, 'Jeans': 49.99, 'Jacket': 89.99, 'Sneakers': 59.99, 'Hat': 15.99}
    print("Before discount:")
    print_prices(price_list)
    for name in price_list:
        price_list[name] = round(price_list[name] * 0.90, 2)
    print("After 10% discount:")
    print_prices(price_list)
