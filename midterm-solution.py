# Expense categories
categories = [
    "Food & Drinks",
    "Transportation",
    "Mobile / Internet",
    "School Supplies",
    "Entertainment"
]


name = input("Student name: ")
budget = float(input("Weekly budget: "))

print("==========================================")
print("WEEKLY EXPENSE -- CATEGORIES")
print("==========================================")


for i in range(len(categories)):
    print(str(i + 1) + ". " + categories[i])

print("==========================================")

expenses = []
total_spent = 0


for i in range(4):
    print("--- EXPENSE", i + 1, "---")
    
    
    while True:
        cat_input = input("Category (0 to skip): ")
        
        
        is_number = True
        for ch in cat_input:
            if ch < '0' or ch > '9':
                is_number = False
                break
        
        if is_number and cat_input != "":
            category = int(cat_input)
            if 0 <= category <= 5:
                break
        
        print("Invalid input. Please enter a number from 0 to 5.")

    if category == 0:
        continue

    description = input("Description: ")
    amount = float(input("Amount: "))

    if amount > (0.25 * budget):
        alert = "! High Expense Alert!"
    else:
        alert = ""

  
    expenses.append((category, description, amount, alert))
    total_spent += amount


remaining = budget - total_spent

if remaining >= 0:
    status = "Budget OK! Keep it up."
else:
    status = "Overspent! Reduce spending."


print("======================================================")
print(name.upper(), "-- WEEKLY EXPENSE LOG")
print("======================================================")
print("Weekly Budget : P" + str(budget))


count = 1
for exp in expenses:
    cat, desc, amt, alert = exp
    print("[" + str(count) + "]", categories[cat - 1])
    print(desc)
    print("P" + str(amt), alert)
    count += 1

print("------------------------------------------------------")
print("Total Spent : P" + str(total_spent))
print("Remaining : P" + str(remaining))
print("Status :", status)
print("======================================================")
