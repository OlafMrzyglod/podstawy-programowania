if __name__ == "__main__":
    product_prices = [2999.99, 149.99, 499.99, 89.99, 1199.99, 349.99, 189.99, 99.99, 249.99, 999.99]
    product_quantities = [5, 20, 10, 15, 7, 12, 25, 18, 9, 4]
    total = 0
    for index in range(len(product_prices)):
        total += product_prices[index] * product_quantities[index]
    print(f"Total stock value: {total:.2f}")
