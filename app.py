#Task 1: Welcome (verifies Python runs)
print("Welcome to my Python program!")
#Task 2: Ask the User for Input
spending = input("How much money did you spend today?$")
#Task 3: Convert Input & Perform a Calculation
amount = float(spending)
weekly_spending = amount * 7
#Task 4: Display the Result Clearly
print(f"You are on track to spend ${weekly_spending:.2f} this week.")
#Task 5: Add Simple Error Handling
try:
    amount = float(spending)
except ValueError:
    print("Please enter a valid number.")
    exit()