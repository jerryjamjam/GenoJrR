import emoji

def main():
    while True:
        emoji_input = input("Input: ").strip()
        emoji_output = emoji.emojize(emoji_input)
        if emoji_input in emoji_output:
            print(f"Output: {emoji_output}")
            break
        elif emoji_input not in emoji_output:
            print(f"Output: {emoji_input}")
            break

main()


































