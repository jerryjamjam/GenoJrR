import random

def main():
    while True:
        inputseed = int(input("Level: "))
        if inputseed is not int:
            break
        if inputseed > 0:
            break

    random.seed(inputseed)
    random_num = random.randint(1, inputseed)

    while True:
        guess = int(input("Guess: "))
        if guess < 1:
            continue
        if guess < random_num:
            print("Too small!")
        if guess > random_num:
            print("Too large!")
        if guess == random_num:
            print("Just right!")
            break
main()

