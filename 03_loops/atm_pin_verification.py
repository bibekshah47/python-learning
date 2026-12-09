# ATM PIN Verification System

correct_pin = 1234
attempts = 3
authenticated = False

while attempts > 0 and not authenticated:

    pin = int(input("Enter your PIN: "))

    if pin == correct_pin:
        authenticated = True
        print("Access granted")

    else:
        attempts -= 1
        print("Incorrect PIN")
        print("Remaining attempts:", attempts)

if not authenticated:
    print("Account locked")