print("Welcome to my Python program!")
spending = input("How much money did you spend today?$")
amount = float(spending)
weekly_spending = amount * 7
print(f"You are on track to spend ${weekly_spending:.2f} this week.")
try:
    amount = float(spending)
except ValueError:
    print("Please enter a valid number.")
    exit()