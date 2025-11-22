"""6.	A company needs a program that reads employee names and their basic salary.
The program should:Calculate total salary including HRA (20%) and DA (10%).
Stop taking input when the user types "stop".Display each employee’s total salary at the end.
Concepts: while loop, arithmetic operations, condition check, formatted output."""



employees = {}

while True:
    name = input("Enter employee name (or type 'stop' to finish): ")

    if name.lower() == "stop":
        break

    salary = float(input(f"Enter basic salary of {name}: "))
    
    # Calculate HRA and DA
    hra = 0.20 * salary
    da = 0.10 * salary
    total_salary = salary + hra + da

    employees[name] = total_salary

print("\n--- Employee Total Salaries ---")
for name, total in employees.items():
    print(f"{name}: {total}")