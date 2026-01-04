import random
secret_number = random.randint(1, 5)
chances = 3
print("Welcome to the Number Guessing Game!")
print("You have 3 chances")
print("I have selected a number between 1 and 5")
while chances > 0:
    user_guess = int(input("Enter your guess: "))
    if user_guess == secret_number:
        print("Nice! You guessed the correct number")
        break
    else:
        chances -= 1
        print("Wrong guess only",chances,"Chances are left")
if chances == 0:
    print("Game over",secret_number,"is the Correct Number")

