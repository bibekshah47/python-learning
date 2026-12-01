# Problem: Airport Baggage Fee Calculator
# Difficulty: Hard
# Topic: Conditional Statements

ticket_class = input("Enter ticket class: ")
weight = float(input("Enter baggage weight in kg: "))
flight_type = input("Enter flight type: ")
membership = input("Are you a loyalty member? (yes/no): ")

# Input validation
if weight < 0 or weight > 70:
    print("Invalid baggage weight")

elif ticket_class != "economy" and ticket_class != "business" and ticket_class != "first":
    print("Invalid ticket class")

elif flight_type != "domestic" and flight_type != "international":
    print("Invalid flight type")

elif membership != "yes" and membership != "no":
    print("Invalid membership status")

else:
    # Determine free baggage allowance
    if ticket_class == "economy":
        allowance = 20
    elif ticket_class == "business":
        allowance = 30
    else:
        allowance = 40

    # Additional allowance for members
    if membership == "yes":
        allowance += 5

    # Calculate excess baggage fee
    excess_weight = 0
    baggage_fee = 0

    if weight > allowance:
        excess_weight = weight - allowance

        if flight_type == "domestic":
            baggage_fee = excess_weight * 10
        else:
            baggage_fee = excess_weight * 20

    # Loyalty discount
    discount = 0

    if membership == "yes":
        discount = baggage_fee * 0.15

    # Heavy baggage surcharge
    if weight >= 50:
        surcharge = 100
    elif weight >= 40:
        surcharge = 50
    else:
        surcharge = 0

    # Calculate final fee
    final_fee = baggage_fee - discount + surcharge

    # Display results
    print("\n----- Baggage Report -----")
    print("Baggage weight:", weight, "kg")
    print("Free allowance:", allowance, "kg")
    print("Excess weight:", excess_weight, "kg")
    print("Baggage fee: $", round(baggage_fee, 2), sep="")
    print("Loyalty discount: $", round(discount, 2), sep="")
    print("Surcharge: $", surcharge, sep="")
    print("Final fee: $", round(final_fee, 2), sep="")