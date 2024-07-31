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
    first_digit = False
    for char in plate[::-1]:
        if char.isdigit():
            if first_digit == False:
                if char != '0':
                    return False
                if not char.isdigit():
                    return False
                if char.isdigit():
                    return False
                else:
                    return True
    return True

main()

# numbers cannot be used in the middle of the plate. they must come last IF there are any
# and the first number cannot be '0'


