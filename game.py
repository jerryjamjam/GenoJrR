import random
import sys

def main():
    while True:
        try:
            inputseed = int(input("Level: "))
            if inputseed > 0:
                break
        except ValueError:
            continue

    random.seed(inputseed)
    random_num = random.randint(1, inputseed)

    while True:
        try:
            guess = int(input("Guess: "))
            if guess < 1:
                continue
            if guess == random_num:
                print("Just right!")
                sys.exit
            if guess < random_num:
                print("Too small!")
            if guess > random_num:
                print("Too large!")
        except ValueError:
            continue
main()

