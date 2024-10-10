import sys
import csv

def main():
    if len(sys.argv) < 2:
        print("Too few command-line arguments")
        sys.exit(1)
    if len(sys.argv) > 2:
        print("Too many command-line arguments")
        sys.exit(1)
    if not sys.argv[1].endswith(".py"):
        print("Not a Python file")
        sys.exit(1)

    try:
        with open(sys.argv[1]) as file:
            rows = 0
            for row in file:
                if row.lstrip() and not row.startswith("#"):
                    rows += 1
            print(rows)
    except FileNotFoundError:
        print("File does not exist")
        sys.exit(1)

main()
