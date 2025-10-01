import random

rando = random.randint(1,10)

guess = input(" Guess a number between 1 and 10")
guess = int(guess)

has_won = False

if guess == rando:
    has_won = True
    print("YOU WON!")
else:
    print("you guessed wrong")
    print("you have 2 guesses left")
    guess= input("Guess a number between 1 and 10")
    guess = int(guess)
    if guess == rando:
        has_won = True
        print("YOU WON!")
    else:
        print("you guessed wrong")
        print("you have 1 guesses left")
        guess = input("Guess a number between 1 and 10")
        guess = int(guess)
        if guess == rando:
            has_won = True
            print("YOU WON!")
        else:
            print("sorry you lose!😢")
print("game over")
