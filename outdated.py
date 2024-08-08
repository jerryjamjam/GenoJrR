import re

def main():
    while True:
        pattern1 = r"^(\d{2})/(\d{2})/(\d{4})$"
        pattern2 = r"^([A-Za-z]+)/(\d{2})/(\d{4})$"

        date = input("Date: ")
        match1 = re.match(pattern1, date)
        match2 = re.match(pattern2, date)

        if match1:
            month, day, year = match1.groups()
            if 1 <= int(day) <= 31:
                print(f"{year}/{month}/{day}")
                break
        elif match2:
            month, day, year = match1.groups()
            if 1<= int(day) <= 31:
                print(f"{year}/{month}/{day}")
                break
        else:
            return

main()
