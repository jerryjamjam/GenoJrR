import sys
import csv

with open(sys.argv) as file:
    reader = csv.DictReader(file)
    rows = 0
    for row in reader:
        if row and not row.startswith("#"):
            rows += 1
            print(rows)

if len(sys.argv) <= 2:
    print("Too few command-line arguments")
    sys.exit(1)
if len(sys.argv) >= 2:
    print("Too many command-line arguments")
    sys.exit(1)
if not sys.argv[1].endswith(".py"):
    print("Not a Python file")
    sys.exit(1)
if FileNotFoundError:
    print("File does not exist")
    sys.exit(1)

