# Name: Mason Corbin
# File Name: Case Study M02.py
# Description: This program accepts student names and GPAs, and then determines whether each student qualifies for the
# Dean's list, Honor Roll, or neither. The program stops when the user inputs "ZZZ" as the last name.

while True:
    last_name = input("Enter student's last name (or ZZZ to quit): ")

    if last_name == "ZZZ":
        print("Exiting student records.")
        break

    first_name = input("Enter student's first name: ")
    gpa = float(input("Enter student's GPA: "))

    if gpa >= 3.5:
        print(f"{first_name} {last_name} has made the Dean's List.")
    elif gpa >= 3.25:
        print(f"{first_name} {last_name} has made the Honor Roll.")
    else:
        print(f"{first_name} {last_name} did not qualify for honors.")

    print()
