# Your expenses
your_expenses = {
    "Hotel": 1200,
    "Food": 800,
    "Transportation": 500,
    "Attractions": 300,
    "Miscellaneous": 200
}

# Partner's expenses
partner_expenses = {
    "Hotel": 1000,
    "Food": 900,
    "Transportation": 600,
    "Attractions": 400,
    "Miscellaneous": 150
}

# Calculate total expenses
your_total = sum(your_expenses.values())
partner_total = sum(partner_expenses.values())

print("Your Total Expense:", your_total)
print("Partner Total Expense:", partner_total)

# Compare total expenses
if your_total > partner_total:
    print("You spent more money.")
elif partner_total > your_total:
    print("Your partner spent more money.")
else:
    print("Both spent the same amount.")

# Find the category with the highest difference
max_difference = 0
highest_category = ""

for category in your_expenses:
    difference = abs(your_expenses[category] - partner_expenses[category])

    if difference > max_difference:
        max_difference = difference
        highest_category = category

print("\nExpense category with the highest difference:")
print(highest_category, ":", max_difference)