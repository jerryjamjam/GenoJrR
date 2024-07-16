def main():
    answer = input("What is the Great Question of Life, the Universe and Everything? ").lower()

    if answer == "42" or answer == "forty two" or answer == "forty-two":
        play("Yes")
    else:
        play("No")

def play(response):
    print(f"Exactly, {response}")

main()
