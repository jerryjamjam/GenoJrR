import csv
import sys

def main():
    if len(sys.argv) < 3:
        print("Too few command-line arguments")
        sys.exit(1)
    if len(sys.argv) > 3:
        print("Too many command-line arguments")
        sys.exit(1)
    if not sys.argv[1].endswith(".csv"):
        print("Not a CSV file")
        sys.exit(1)

    try:
        with open(sys.argv[1]) as file:
            new_rows = []
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                 name = row[0]
                 house = row[1]
                 first, last = name.strip().split(", ")
                 new_row = {"first": first, "last": last, "house": house}
                 new_rows.append(new_row)
    except FileNotFoundError:
        print(f"Could not read {sys.argv[1]}")
        sys.exit(1)

    with open(sys.argv[2], 'w', newline= '') as newfile:
        writer = csv.DictWriter(newfile, fieldnames = ["first", "last", "house"], quoting=csv.QUOTE_ALL)
        if newfile.tell() == 0:
            writer.writeheader()
        for row in new_rows:
            writer.writerow(row)

if __name__ == "__main__":
    main()



