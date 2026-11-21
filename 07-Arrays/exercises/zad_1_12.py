if __name__ == "__main__":
    categories = ['Food', 'Transport', 'Rent', 'Entertainment']
    expenses = [500, 150, 1000, 200]
    index = expenses.index(max(expenses))
    print(f"Most expensive category: {categories[index]} ({expenses[index]})")
