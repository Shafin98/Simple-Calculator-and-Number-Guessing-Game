import random

print("Welcome to the Number Guessing Game!\nTry to guess the number between 1 and 100.")

def number(text):
    while True:
        try:
            return int(input(text))
        except ValueError:
            print("Please enter a numerical value\n===============================")

def guess():
    guessed = False
    count = 0
    random_number = random.randint(1, 100)

    while not guessed:
        num = number("Enter your guess: ")
        count += 1

        if num == random_number:
            guessed = True
            print(f"Congratulations! You've guessed the number in {count} attempts.")
        elif num < random_number:
            print("Too low!")
        else:
            print("Too high!")


guess()



