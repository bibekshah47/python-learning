print("----- Car Rental System -----")

age = int(input("Enter your age: "))
license_status = input("Valid driving license (yes/no): ")
car_type = input("Car type (economy/suv/luxury): ")
days = int(input("Number of rental days: "))
member = input("Are you a member (yes/no): ")
insurance = input("Include insurance (yes/no): ")

# Input validation
if age <= 0:
    print("Invalid age")

elif days <= 0:
    print("Invalid rental duration")

elif car_type != "economy" and car_type != "suv" and car_type != "luxury":
    print("Invalid car type")

elif license_status != "yes" and license_status != "no":
    print("Invalid license status")

elif member != "yes" and member != "no":
    print("Invalid membership status")

elif insurance != "yes" and insurance != "no":
    print("Invalid insurance selection")

# Check eligibility
elif age < 18:
    print("You must be at least 18 years old")

elif license_status == "no":
    print("A valid driving license is required")

elif car_type == "luxury" and age < 25:
    print("You must be at least 25 to rent a luxury car")

else:
    # Determine daily rental price
    if car_type == "economy":
        daily_rate = 40

    elif car_type == "suv":
        daily_rate = 75

    else:
        daily_rate = 120

    # Calculate original cost
    original_cost = daily_rate * days

    # Rental duration discount
    if days >= 14:
        duration_discount = original_cost * 0.20

    elif days >= 7:
        duration_discount = original_cost * 0.10

    else:
        duration_discount = 0

    subtotal = original_cost - duration_discount

    # Membership discount
    if member == "yes":
        member_discount = subtotal * 0.05

    else:
        member_discount = 0

    subtotal -= member_discount

    # Young driver surcharge
    if age < 25:
        age_surcharge = days * 20

    else:
        age_surcharge = 0

    subtotal += age_surcharge

    # Insurance cost
    if insurance == "yes":
        insurance_cost = days * 15

    else:
        insurance_cost = 0

    subtotal += insurance_cost

    # Calculate tax and final amount
    tax = subtotal * 0.08
    final_amount = subtotal + tax

    # Display rental summary
    print("\n----- Rental Summary -----")
    print("Car type:", car_type)
    print("Rental days:", days)
    print("Original cost: $", round(original_cost, 2))
    print("Duration discount: $", round(duration_discount, 2))
    print("Member discount: $", round(member_discount, 2))
    print("Age surcharge: $", round(age_surcharge, 2))
    print("Insurance cost: $", round(insurance_cost, 2))
    print("Subtotal: $", round(subtotal, 2))
    print("Tax: $", round(tax, 2))
    print("Final amount: $", round(final_amount, 2))

    print("\nThank you for renting with us!")