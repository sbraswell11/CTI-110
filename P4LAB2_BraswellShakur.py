# Shakur Braswell
# December 10, 2026
# P3HW2_BraswellShakur.py
# Run a program that asks the user to input a integer


#Get integer input from the user
#Determine if the integer is positive or negative
#if number is positive, display multiplication table
#if number is negative, tell user program cannot accept it
#ask user to run again?
#if yes, run program
#if no, end program

run_again = "yes"

while run_again != "no":
    
    user_num = int(input("Enter integer: "))

    if user_num >= 0:
        #display multiplication for that number and range (1-12)
        for item in range(1, 13):
            print(f"{user_num} * {item} = {user_num * item}")
    else:
        print("This program does not handle negative values.")

    run_again = input("Would you like to run the program again? ")

#Loop has broken. User entered 'no'
print("Program is ending....")
