num = int(input("Enter a number: "))

if num <= 0:
    print("Invalid input")

else:
    while num >= 0:
        if num == 3:
            print(num, "- Get ready!")

        elif num == 0:
            print(num, "- Launch")

        else:
            print(num)

        num -= 1