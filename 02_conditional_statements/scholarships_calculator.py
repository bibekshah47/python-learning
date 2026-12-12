gpa = float(input("Enter your GPA: "))
income = float(input("Enter annual family income: "))
volunteer_hours = int(input("Enter volunteer hours: "))
disciplinary_record = input("Disciplinary record (yes/no): ")

# Input validation
if gpa < 0 or gpa > 4:
    print("Invalid GPA")

elif income < 0 or volunteer_hours < 0:
    print("Invalid income or volunteer hours")

elif disciplinary_record != "yes" and disciplinary_record != "no":
    print("Invalid disciplinary record")

else:
    # Check scholarship eligibility
    if gpa >= 3.0 and volunteer_hours >= 20 and disciplinary_record == "no":

        # Determine basic scholarship
        if gpa >= 3.8:
            if income < 40000:
                scholarship = 10000
            else:
                scholarship = 7000

        elif gpa >= 3.5:
            if income < 40000:
                scholarship = 6000
            else:
                scholarship = 4000

        else:
            if income < 40000:
                scholarship = 3000
            else:
                scholarship = 1500

        # Additional volunteer bonus
        if volunteer_hours >= 100:
            bonus = 1000
        elif volunteer_hours >= 50:
            bonus = 500
        else:
            bonus = 0

        # Calculate total scholarship
        total = scholarship + bonus

        # Apply maximum scholarship limit
        if total > 10000:
            total = 10000

        # Display results
        print("\n----- Scholarship Report -----")
        print("Status: Eligible")
        print("Basic scholarship: $", scholarship, sep="")
        print("Volunteer bonus: $", bonus, sep="")
        print("Final scholarship: $", total, sep="")

    else:
        print("You are not eligible for a scholarship")

        # Display reasons for rejection
        if gpa < 3.0:
            print("Reason: GPA is too low")

        if volunteer_hours < 20:
            print("Reason: Insufficient volunteer hours")

        if disciplinary_record == "yes":
            print("Reason: Disciplinary record")