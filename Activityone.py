import random

secret_number = random.randint(1, 50)

attempts = 5
won = False

while attempts > 0:

    guess = int(input("Guess the secret number (1-50): "))

    if guess == secret_number:
        print("🎉 Congratulations! You guessed correctly!")
        won = True
        break

    elif abs(guess - secret_number) > 20:
        print("🧊 Ice cold!")

    elif abs(guess - secret_number) > 10:
        print("🥶 Cold!")

    elif abs(guess - secret_number) > 5:
        print("🌶️ Warm!")

    else:
        print("🔥 Hot!")

    attempts -= 1

    if attempts > 0:
        print("Remaining attempts:")

        for i in range(attempts):
            print("❤️", end=" ")

        print()

if won:
    print("You won the game!")
else:
    print("Game Over!")
    print("The secret number was:", secret_number)

