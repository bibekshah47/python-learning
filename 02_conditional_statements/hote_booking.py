print("----- Hotel Booking System -----")

room_type = input("Room type (standard/deluxe/suite): ")
nights = int(input("Number of nights: "))
member = input("Are you a member (yes/no): ")
season = input("Season (peak/off): ")
breakfast = input("Include breakfast (yes/no): ")

# Input validation
if room_type != "standard" and room_type != "deluxe" and room_type != "suite":
    print("Invalid room type")

elif nights <= 0:
    print("Invalid number of nights")

elif member != "yes" and member != "no":
    print("Invalid membership status")

elif season != "peak" and season != "off":
    print("Invalid season")

elif breakfast != "yes" and breakfast != "no":
    print("Invalid breakfast selection")

else:
    # Determine room price
    if room_type == "standard":
        price_per_night = 100

    elif room_type == "deluxe":
        price_per_night = 180

    else:
        price_per_night = 300

    # Calculate original booking cost
    original_cost = price_per_night * nights

    # Length-of-stay discount
    if nights >= 7:
        stay_discount = original_cost * 0.20

    elif nights >= 3:
        stay_discount = original_cost * 0.10

    else:
        stay_discount = 0

    subtotal = original_cost - stay_discount

    # Membership discount
    if member == "yes":
        member_discount = subtotal * 0.05

    else:
        member_discount = 0

    subtotal = subtotal - member_discount

    # Seasonal surcharge
    if season == "peak":
        surcharge = subtotal * 0.25

    else:
        surcharge = 0

    subtotal = subtotal + surcharge

    # Breakfast cost
    if breakfast == "yes":
        if room_type == "suite":
            breakfast_cost = 0
        else:
            breakfast_cost = 15 * nights

    else:
        breakfast_cost = 0

    subtotal = subtotal + breakfast_cost

    # Calculate tax
    tax = subtotal * 0.08

    # Calculate final amount
    final_amount = subtotal + tax

    # Display booking summary
    print("\n----- Booking Summary -----")

    print("Room type:", room_type)
    print("Number of nights:", nights)
    print("Original cost: $", round(original_cost, 2))
    print("Stay discount: $", round(stay_discount, 2))
    print("Member discount: $", round(member_discount, 2))
    print("Season surcharge: $", round(surcharge, 2))
    print("Breakfast cost: $", round(breakfast_cost, 2))
    print("Subtotal: $", round(subtotal, 2))
    print("Tax: $", round(tax, 2))
    print("Final amount: $", round(final_amount, 2))

    print("\nThank you for booking!")