"""3.	You’re building a small program for a school.The user must enter the student’s name
 and marks in three subjects.The program should calculate the total, average, and display
   a grade.If marks are not between 0 and 100, show an error message.
Concepts: Input/Output, data validation, arithmetic, if–elif–else."""



name = input("Enter student's name: ")
mark1 = int(input("Enter mark for subject 1 (0-100): "))
mark2 = int(input("Enter mark for subject 2 (0-100): "))
mark3 = int(input("Enter mark for subject 3 (0-100): "))

# Validate marks
if not (0 <= mark1 <= 100 and 0 <= mark2 <= 100 and 0 <= mark3 <= 100):
    print("Error: Marks must be between 0 and 100.")
else:
    # Calculate total and average
    total = mark1 + mark2 + mark3
    average = total / 3

    # Determine the grade (example grading scale)
    if average >= 90:
        grade = 'A'
    elif average >= 80:
        grade = 'B'
    elif average >= 70:
        grade = 'C'
    elif average >= 60:
        grade = 'D'
    else:
        grade = 'F'

    # Display the results
    print(f"\nStudent Name: {name}")
    print(f"Total Marks: {total}")
    print(f"Average Percentage: {average:.2f}%")
    print(f"Grade: {grade}")