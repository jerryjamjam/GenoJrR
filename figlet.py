from sys import argv
import sys
import pyfiglet
import random

def main():
        figlet = pyfiglet.Figlet()
        if len(argv) == 1:
            sys.exit
        if not argv[1].isdigit:
             sys.exit
        if len(argv) == 3 and (argv[1] == "-f" or argv[1] == "--font"):
            font_name = argv[2]
            figlet = pyfiglet.Figlet(font = font_name)
            user_input = input("Input: ")
            output = figlet.renderText(user_input)
            print(f"Output:\n\n{output}")
        elif len(argv) == 0:
            user_input = input("Input: ")
            font_list = figlet.getFonts()
            random_font = random.choice(font_list)
            figlet = pyfiglet.Figlet(font = random_font)
            output = figlet.renderText(user_input)
            print(f"Output:\n{output}")
    
main()
