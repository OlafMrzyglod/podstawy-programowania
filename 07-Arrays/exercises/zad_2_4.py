meal_plan = [['Oatmeal', 'Grilled Chicken Salad', 'Spaghetti'], ['Pancakes', 'Sandwich', 'Steak'], ['Smoothie', 'Chicken Wrap', 'Salmon'], ['Eggs', 'Pasta', 'Soup'], ['Toast', 'Burrito', 'Pizza'], ['Cereal', 'Salad', 'Fish Tacos'], ['Bagel', 'Rice and Beans', 'Stir-fry']]

def weekday(n):
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    if not 1 <= n <= 7:
        raise ValueError("Day number must be between 1 and 7")
    return weekdays[n - 1]

def day_meal_plan(meal_plan, day_number):
    if not 1 <= day_number <= len(meal_plan):
        raise ValueError("Invalid day number")
    return ", ".join(meal_plan[day_number - 1])

if __name__ == "__main__":
    print("WEEKLY MEAL PLAN")
    print("(Breakfast, Lunch, Dinner)")
    print("==========================")
    for day in range(1, 8):
        print(f"{weekday(day)}: {day_meal_plan(meal_plan, day)}")
