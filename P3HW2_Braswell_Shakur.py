# Shakur Braswell
# December 9, 2026
# P3HW2_BraswellShakur.py
# This program will prompt the user to enter employee name, number of hours worked, and employee pay rate.  The program will then calculate the gross pay and display the results.

# request employee info
name = input("Enter employee name: ")
hours = float(input("Enter number of hours worked: "))
pay_rate = float(input("Enter employee pay rate: "))

# Evaluate overtime pay
if hours > 40:
    # Calculate overtime pay
    overtime_hours = hours - 40
    # Calculate overtime pay
    overtime_pay = overtime_hours * (pay_rate * 1.5)
    # Calculate slary for regular hours
    regular_pay = 40 * pay_rate
    # Calculate gross pay
    gross_pay = regular_pay + overtime_pay
else:
    overtime_pay = 0
    overtime_hours = 0
    regular_pay = hours * pay_rate
    gross_pay = regular_pay

# Display results
print("\n-----------------------------------------------")
print(f"{'Employee Name:':<15}{name}")
print(f"{'Hours Worked:':<15}{'Pay Rate:':<15}{'Overtime Hours:':<20}{'Overtime Pay:':<20}{'Regular Pay:':<25}{'Gross Pay:':<35}")
print("-----------------------------------------------------------------------------------------------------------------------------")
print(f"{hours:.2f}{'':<15}${pay_rate:.2f}{'':<10}{overtime_hours:.2f}{'':<10}${overtime_pay:.2f}{'':<20}${regular_pay:.2f}{'':<25}${gross_pay:.2f}")


