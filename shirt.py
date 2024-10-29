import csv
import sys
import string

def main():
    if len(sys.argv) < 3:
        print("Too few command-line arguments")
        sys.exit(1)
    if len(sys.argv) > 3:
        print("Too many command-line arguments")
        sys.exit(1)
    if not sys.argv[1].endswith(".jpg") or not sys.argv[2].endswith("jpg"):
        print("Invalid output")
        sys.exit(1)
    if sys.argv[1].split(".")[-1] != sys.argv[2].split(".")[-1]:
        print("Input and output have different extensions")
        sys.exit(1)
    

    try:
        print("hi")
    except FileNotFoundError:
        print("Input does not exist")
        sys.exit(1)



if __name__ == "__main__":
    main()
