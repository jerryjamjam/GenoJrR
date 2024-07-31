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
    if not plate[-1].isdigit() and not plate[-2].isdigit():
            return False
    first_digit = False
    for letter in plate:
        if letter.isdigit():
            if first_digit == False:
                if letter == '0':
                    return False
                first_digit = True
            else:
                return True

main()

# must start with atleast two letters done
# max 6 min 2 done
# numbers must come at the end done
# first number cannot be 0
# no puncuation marks or spaces done

