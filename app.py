print("Welcome to my Python program!")
spending = input("How much money did you spend today?$")
try:
    amount = float(spending)
except ValueError:
    print("Please enter a valid number.")
    exit()
weekly_spending = amount * 7
print(f"You are on track to spend ${weekly_spending:.2f} this week.")
Clean up code; add comments; finalize program