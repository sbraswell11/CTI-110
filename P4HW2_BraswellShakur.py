# Shakur Braswell
# December 10, 2026
# P4HW2_BraswellShakur.py
# The program will calculate gross pay for multiple employees, determined by user, and also calculates total amount paid for overtime, total amount paid for regular pay and total amount paid for all employees.


#Ask the user to enter an employee name or "Done" to terminate.
#While the employee name is not "Done"
#Ask how many hours the employee worked.
#Ask for the employee's pay rate.
#If hours worked are greater than 40:
#Calculate overtime hours.
#Calculate overtime pay using 1.5 times the pay rate.
#Calculate regular pay for 40 hours.
#Calculate gross pay.
#Otherwise, Overtime hours and overtime pay are zero.
#Calculate regular pay using hours worked times pay rate.
#Calculate gross pay.
#Add employee pay to the totals.
#Add one to the employee count.
#Display employee information and pay results.
#Ask for another employee name or "Done".
#Display total number of employees
#Display total overtime pay.
#Display total regular pay.
#Display total gross pay.
#End program.

#Set starting values
total_employees = 0
total_overtime_pay = 0
total_regular_pay = 0
total_gross_pay = 0

#request employee info
name = input("Enter employee name (or 'Done' to finish): ")

while name != "Done":
    hours = float(input(f"How many hours did {name} work? "))
    pay_rate = float(input(f"What is {name}'s pay rate? "))

    # Evaluate overtime pay
    if hours > 40:
        overtime_hours = hours - 40

        # Calculate overtime pay
        overtime_pay = overtime_hours * (pay_rate * 1.5)

        # Calculate salary for regular hours
        regular_pay = 40 * pay_rate

        # Calculate gross pay
        gross_pay = regular_pay + overtime_pay

    else:
        overtime_pay = 0
        overtime_hours = 0
        regular_pay = hours * pay_rate
        gross_pay = regular_pay

    # Calculate totals
    total_employees = total_employees + 1
    total_overtime_pay = total_overtime_pay + overtime_pay
    total_regular_pay = total_regular_pay + regular_pay
    total_gross_pay = total_gross_pay + gross_pay

    # Display results
    print("\n-----------------------------------------------")
    print(f"{'Employee name:':<15}{name}")
    print(f"{'Hours Worked':<15}{'Pay Rate':<15}{'OverTime':<15}{'OverTime Pay':<20}{'RegHour Pay':<20}{'Gross Pay':<15}")
    print("----------------------------------------------------------------------------------------------------------")
    print(f"{hours:<15.1f}${pay_rate:<14.2f}{overtime_hours:<15.1f}${overtime_pay:<19.2f}${regular_pay:<19.2f}${gross_pay:<15.2f}")

    # Ask for another employee
    name = input('\nEnter employee name or "Done" to terminate: ')

#Display final totals
print("\nTotal number of employees entered:", total_employees)
print(f"Total amount paid for overtime: ${total_overtime_pay:.2f}")
print(f"Total amount paid for regular hours: ${total_regular_pay:.2f}")
print(f"Total amount paid in gross: ${total_gross_pay:.2f}")