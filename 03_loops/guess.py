secret_number = 47
attempts = 5
guessed = False

print("Welcome to the Number Guessing Game!")

while attempts > 0 and not guessed:

    guess = int(input("Guess a number (1-100): "))

    if guess < 1 or guess > 100:
        print("Invalid number. Try again.")

    else:
        attempts -= 1

        if guess == secret_number:
            guessed = True
            print("Congratulations! You won!")

        elif guess > secret_number:
            print("Too high!")
            print("Remaining attempts:", attempts)

        else:
            print("Too low!")
            print("Remaining attempts:", attempts)

if not guessed:
    print("Game over!")
    print("The secret number was:", secret_number)