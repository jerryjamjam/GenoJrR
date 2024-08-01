def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(plate):
    if not plate.isalnum():
        return False
    if len(plate) > 6 or len(plate) < 2:
        return False
    if not plate[0].isalpha() and not plate[1].isalpha():
        return False
    #index is a variable that holds the currect index of the loop.
    for index, char in enumerate(plate):
        if char.isdigit():
            first_digit = index
            if plate[first_digit] == '0':
                return False
            break
    for char in plate[first_digit:]:
        if not char.isdigit():
            return False
    else:
        return True

main()

# numbers cannot be used in the middle of the plate. they must come last IF there are any
# and the first number cannot be '0'

