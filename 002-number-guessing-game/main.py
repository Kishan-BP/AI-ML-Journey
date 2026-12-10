import random

print("===== NUMBER GUESSING GAME =====")

secret_number = random.randint(1, 10)

difficulty = input("Choose difficulty (easy/medium/hard): ").lower()

if difficulty == "easy":
    attempts = 10
elif difficulty == "medium":
    attempts = 5
elif difficulty == "hard":
    attempts = 3
else:
    print("Invalid difficulty! Defaulting to medium.")
    attempts = 5

print("You have", attempts, "attempts.")

won = False

while attempts > 0:
    guess = int(input("Guess the number (1-10): "))

    if guess == secret_number:
        print("Correct! You won!")
        won = True
        break

    elif guess < secret_number:
        print("Too low!")

    else:
        print("Too high!")

    attempts = attempts - 1
    print("Attempts remaining:", attempts)

if not won:
    print("Game over! The number was", secret_number)