#Expenses program

name = input("Student name: ")
budget = float(input("Weekly budget: "))


categories = [
    "Food & Drinks",
    "Transportation",
    "Mobile / Internet",
    "School Supplies",
    "Entertainment"
]

print("\n" + "="*42)
print("   WEEKLY EXPENSE -- CATEGORIES")
print("="*42)


examples = [
    "Lunch, snacks, coffee",
    "Bus, jeepney, ride-share",
    "Load, data plan, WiFi top-up",
    "Notebook, pen, bond paper",
    "Games, movies, hangout"
]

for i in range(len(categories)):
    print(f" {i+1}. {categories[i]:<20} [e.g. {examples[i]}]")

print("="*42)


expenses = []


for i in range(4):
    print(f"\n--- EXPENSE {i+1} ---")
    cat_num = int(input("Category (0 to skip): "))

    if cat_num == 0:
        continue

   
    if 1 <= cat_num <= 5:
        desc = input("Description: ")
        amount = float(input("Amount: "))

   
        alert = ""
        if amount > 0.25 * budget:
            alert = "! High Expense Alert!"

        expenses.append({
            "category": categories[cat_num - 1],
            "description": desc,
            "amount": amount,
            "alert": alert
        })
    else:
        print("Invalid category. Skipping...")


total_spent = sum(item["amount"] for item in expenses)
remaining = budget - total_spent

if remaining >= 0:
    status = "Budget OK! Keep it up."
else:
    status = "Overspent! Reduce spending."


print("\n" + "="*54)
print("              WEEKLY EXPENSE REPORT")
print("="*54)
print(f"Student Name   : {name}")
print(f"Weekly Budget  : P{budget:.2f}")
print("-"*54)

if expenses:
    for i, item in enumerate(expenses, 1):
        print(f"{i}. [{item['category']}]")
        print(f"   {item['description']} - P{item['amount']:.2f} {item['alert']}")
else:
    print("No expenses logged.")

print("-"*54)
print(f"Total Spent    : P{total_spent:.2f}")
print(f"Remaining      : P{remaining:.2f}")
print(f"Status         : {status}")
print("="*54)
