def main():
    answer = input("What is the Great Question of Life, the Universe and Everything? ").lower()

    if answer == "42" or answer == "forty two" or answer == "forty-two":
        play("yes")
    else:
        play("The universe is unknown to you")

def play(response):
    print(f"Exactly, {response}")

main()
