import re
import sys

def main():
    try:
        hrs = input("Hours? ").upper()
        extracted_tuple = extract(hrs)
        if extracted_tuple is None:
            raise ValueError("Invalid format")

        time1, time2, part1, part2, addon1, addon2 = extracted_tuple
        if addon1 >= 60:
            raise ValueError("cant be over 59")
        if addon2 >= 60:
            raise ValueError("cant be over 59")
        converted_times = convert(time1, time2, part1, part2)
        if converted_times is None:
            raise ValueError("Invalid format")


        concat = concatinate(*converted_times, addon1, addon2)
        if concat is None:
            raise ValueError("Invalid format")
        if "to" not in concat:
            sys.exit(1)

        print(concat)
    except ValueError:
        print("ValueError")

def extract(hrs):
    if extracted_time := re.search(r"(\d{1,2})(:\d{2})?\s?(AM|PM)\s+to\s+(\d{1,2})(:\d{2})?\s?(AM|PM)", hrs, re.IGNORECASE):
        time1 = extracted_time.group(1)
        time2 = extracted_time.group(4)
        part1 = extracted_time.group(3)
        part2 = extracted_time.group(6)
        if extracted_time.group(2) == None:
            addon1 = ":00"
        else:
            addon1 = extracted_time.group(2)
        if extracted_time.group(5) == None:
            addon2 = ":00"
        else:
            addon2 = extracted_time.group(5)
        return time1, time2, part1, part2, addon1, addon2
    else:
        print("No match")
        return None

def convert(time1, time2, part1, part2):
    converted_time1 = None
    converted_time2 = None
    if part1 == "AM":
        converted_time1 = time1 if time1 != "12" else "00"
    elif part1 == "PM":
        converted_time1 = time1 if time1 == "12" else str(int(time1)+12)
    if part2 == "AM":
        converted_time2 = time2 if time2 != "12" else "00"
    elif part2 == "PM":
        converted_time2 = time2 if time2 == "12" else str(int(time2)+12)
    if len(converted_time1) == 1:
        converted_time1 = "0" + converted_time1
    if len(converted_time2) == 1:
        converted_time2 = "0" + converted_time2

    return converted_time1, converted_time2

def concatinate(converted_time1, converted_time2, addon1, addon2):
    concat = converted_time1 + addon1 + " " + "to" + " " + converted_time2 + addon2
    return concat

if __name__ == "__main__":
    main()
