# Shakur Braswell
# December 10, 2026
# P5LAB_BraswellShakur.py
# This program allows the user to enter a money (float) with a random float value


#Get value from user
import random

#Generate a random amount owed

amount_owed = round(random.uniform(0.01, 100.00), 2)

print(f"You owe ${amount_owed:.2f}")

#Prompt the user for cash

cash = float(input("How much cash will you put in the self-checkout? "))

#Calculate the change owed

change = round(cash - amount_owed, 2)

print(f"Change is: ${change:.2f}")

#Create the disperse_change function
def disperse_change(change):

# Converting the value to an integer
    change = round(change * 100)

# Determine how many coins are needed
    num_dollars = change // 100
    change = change - (num_dollars * 100)

    num_quarters = change // 25
    change = round(change) - (num_quarters * 25)

    num_pennies = round(change)

    if num_dollars > 0:
        print(f"{num_dollars} Dollars")

    if num_quarters > 0:
        print(f"{num_quarters} Quarters")

    if num_pennies > 0:
        print(f"{num_pennies} Pennies")

disperse_change(change)