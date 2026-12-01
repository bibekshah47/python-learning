# Problem: Employee Salary Calculator
# Difficulty: Hard
# Topic: Conditional Statements

basic_salary = float(input("Enter basic salary: "))
experience = int(input("Enter years of experience: "))
rating = int(input("Enter performance rating (1-5): "))

# Input validation
if basic_salary <= 0 or experience < 0:
    print("Invalid salary or experience")

elif rating < 1 or rating > 5:
    print("Invalid performance rating")

else:
    # Experience bonus
    if experience >= 10:
        experience_bonus = basic_salary * 0.20
    elif experience >= 5:
        experience_bonus = basic_salary * 0.10
    else:
        experience_bonus = basic_salary * 0.05

    # Performance bonus
    if rating == 5:
        performance_bonus = basic_salary * 0.15
    elif rating == 4:
        performance_bonus = basic_salary * 0.10
    elif rating == 3:
        performance_bonus = basic_salary * 0.05
    else:
        performance_bonus = 0

    # Calculate gross salary
    gross_salary = basic_salary + experience_bonus + performance_bonus

    # Tax deduction
    if gross_salary >= 10000:
        tax = gross_salary * 0.25
    elif gross_salary >= 5000:
        tax = gross_salary * 0.15
    elif gross_salary >= 3000:
        tax = gross_salary * 0.10
    else:
        tax = 0

    # Calculate final salary
    final_salary = gross_salary - tax

    # Display results
    print("\n----- Salary Report -----")
    print("Basic salary: $", round(basic_salary, 2), sep="")
    print("Experience bonus: $", round(experience_bonus, 2), sep="")
    print("Performance bonus: $", round(performance_bonus, 2), sep="")
    print("Gross salary: $", round(gross_salary, 2), sep="")
    print("Tax deduction: $", round(tax, 2), sep="")
    print("Final salary: $", round(final_salary, 2), sep="")