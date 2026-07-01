import random

number = random.randint(1, 20)
attempt_left = 5
guess = None

print("Welcome to the Number Guessing Game!")
while attempt_left > 0:
    try:
        guess = int(input("Guess the number (1-20): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if guess == number:
        print(f"Congratulations! You guessed the number {number} in {attempt_left} attempts.")
        break
    else:
        attempt_left -= 1
        if guess < number:
            print("Your guess is too low.")
        if guess > number:
            print("Your guess is too high.")
    if attempt_left == 0:
        print("NO more attempts left!")
        break