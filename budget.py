income = float(input("Enter your monthly income: "))
expenses = float(input("Enter your total expenses: "))

savings = income - expenses
print(f"Your total savings: {savings}")

if savings > 0:
    print("Great job! You saved money this month.")
elif savings == 0:
    print("You broke even this month.")
else:
    print("Warning: You spent more than your income.")