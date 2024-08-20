import random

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
            print(f"seed is {inputseed} and guess is {guess}")
            if guess == random_num:
                print("Just right!")
                break
            if guess < random_num:
                print("Too small!")
            if guess > random_num:
                print("Too large!")
        except ValueError:
            continue
main()

