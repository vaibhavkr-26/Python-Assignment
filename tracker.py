# tracker.py
# Sumbitted By: Vaibhav Kumar
# Roll no.: 2501730427
# Course: Probelm Solving Using Python
# Section: G
# Sumbited To: Ms. Neha kaushik
# Date: 13-11-2025
# Project: Daily Calorie Tracker


from datetime import datetime

#  Task - 1 : Welcome Intro

print()
print("---------------------------------------------")
print("    Welocome to the Daily Calorie Tracker")
print("---------------------------------------------")
print()
print("--> Log your meals and calories and see if you stay within your daily limit.")
print()

# Task - 2 : Collecting the user data
    
meals = []
calories = []


n = int(input("Enter the number of meals: "))
for i in range(n):
    while True:
        meal = input(f"Enter the #{i + 1} meal name: ")
        if not meal :
            print("Enter meal name.")
            continue   
        elif meal.isalpha():
            meals.append(meal)
            break
        else:
            print("Enetr valid input.")
            continue
    while True:
        cal = float(input("Enter caloire: "))
        if not cal:
            print("Please enter calorie.")
            continue
        elif isinstance(cal, float):
            calories.append(cal)
            break
        else:
            print("Enter valid input.")
            continue
        
# Task - 3 : For calculating calorie
total = sum(calories)
average = total / len(calories)

limit = float(input("\nEnter calorie limit: "))

# Task - 4 : For checking wether the calorie is within the limit or not.

print("\nChecking report...")
if total > limit:
    print("Warning: Your have exceeded your daliy calorie limit.")
else:
    print("Excellent, Your daily calorie is within the limit.")
    
# Task - 5 : For Showing Report.
    
print("\n ----------- Calorie Report ----------- ")
print("Meal Names\t\tcalories")
print()
for i in range(n):
    print(f"{i + 1}.{meals[i]:<15}\t{calories[i]:.2f}")
print("----------------------------------------")

print(f"Total:\t\t{total:.2f}")
print(f"Average:\t{average:.2f}")
        
# Task - 6 : For Saving the user report.

save = input("\nDo you want to save this file report. (yes/no): ").lower()

if save == "yes":
    filename = "report.txt"
    with open(filename, "a") as file:
        file.write("\n------------------- Daily Calorie Tracker -------------------\n")
        file.write(f"Report Date & Time: {datetime.now()}\n\n")
        file.write("Meal Name\t\tCalories\n")
        file.write("---------------------------------\n")
        
        for i in range(len(meals)):
            file.write(f"{i + 1}.{meals[i]:<15}\t{calories[i]:.2f}\n")
            
        file.write("---------------------------------\n")
        file.write(f"Total:\t\t{total:.2f}\n")
        file.write(f"Average:\t{average:.2f}\n")
        file.write(f"Limit:\t\t{limit:.2f}\n")
        file.write(f"Status:\t\t{'Exceeded Limit ' if total > limit else 'Within Limit '}\n")
    print(f" Report saved successfully!")
    print()
else:
    print("Report not saved. Exiting program.")
        