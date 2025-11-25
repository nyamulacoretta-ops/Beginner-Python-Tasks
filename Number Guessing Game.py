#Number generating game
from random import random, randrange

print("Welcome to the Number Guessing Game")
print("The game will generate a random number between 1 and 100. You task is to guess the number")
random_number = randrange(1, 100)

max_attempts = 10
guesses = 0
guess = int(input("Guess the number: "))

while True and guesses < max_attempts:
    if guess == random_number:
        print("Congratulations! You guessed the number")
        break
    if guess > random_number:
        print("Your guess is too high")
        guess = int(input("Guess the number: "))
        guesses += 1
        continue
    else:
        print("Your guess is too low")
        guess = int(input("Guess the number: "))
        guesses += 1
        continue

if guesses == max_attempts:
    print("Attempts exceeded")


