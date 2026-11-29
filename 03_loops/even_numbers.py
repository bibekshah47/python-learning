n = int(input("Enter a number: "))

if n <= 0:
    print("Invalid input")
else:
    x = 2

    while x<=n:
        print(x)
        x += 2

    print("Done")