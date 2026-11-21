monthly_expenses = [[200, 50, 100], [180, 60, 110], [220, 55, 105], [210, 65, 95]]

if __name__ == "__main__":
    category_totals = [0, 0, 0]
    week_totals = []
    month_total = 0
    for week in monthly_expenses:
        week_total = 0
        for category in range(len(week)):
            category_totals[category] += week[category]
            week_total += week[category]
        week_totals.append(week_total)
        month_total += week_total
    print("MONTHLY EXPENSES")
    print("----------------")
    for category, total in zip(("Food", "Transport", "Utilities"), category_totals):
        print(f"{category}: {total}")
    for index in range(len(week_totals)):
        print(f"Week {index + 1}: {week_totals[index]}")
    print("TOTAL:", month_total)
