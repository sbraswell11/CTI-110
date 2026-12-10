# Shakur Braswell
# December 10, 2026
# P4HW1_BraswellShakur.py
# This program will ask the user to input the number of scores they would like to enter


#Get score input from the user asking how many scores they would like to enter
#Determine if the score is valid (0-100)
#If score is invalid, ask for a VALID score to be entered
#scores will be stored in a list
#list will have the lowest score entered, score list after dropping the lowest score, and the average of the remaining scores in a modified list
#program will determine the letter grad for the calculated average and display it to the user
#ask user to run again?
#if yes, run program
#if no, end program

user_num = int(input("How many scores do you want to enter? "))
scores = []

#loop through the number of scores
for item in range(user_num):
    score = float(input(f"Enter score {item + 1}: "))

    while score < 0 or score > 100:
        print("INVALID Score entered!!!! Score must be between 0 and 100.")
        score = float(input(f"Enter score {item + 1}: "))

    scores.append(score)

#Determine the lowest score in the list
lowest_score = min(scores)
print("Lowest score:", lowest_score)

#Drop the lowest score
modified_list = scores.copy()
modified_list.remove(lowest_score)

print("Score list:", scores)
print("Modified list:", modified_list)

#Calculate the average
average = sum(modified_list) / len(modified_list)
print("Average:", average)

#Determine the letter grade
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

#Display results
print("----------------Results----------------")
print(f"Lowest Score  : {lowest_score}")
print(f"Modified List : {modified_list}")
print(f"Scores Average: {average:.2f}")
print(f"Grade         : {grade}")
print("---------------------------------------")
