import string

def main():
    plate = input("Plate: ")
    change = str.maketrans('', '', string.punctuation + ' ')
    new_plate = plate.translate(change).upper()
    if (len(new_plate) > 6
    or len(new_plate) < 2
    or not (new_plate[0].isalpha() and new_plate[1].isalpha())
    or not (new_plate[-1].isdigit() and new_plate[-2].isdigit())):
        print("invalid plate")
    first_digit = False
    for letter in new_plate:
        if letter.isdigit():
            if first_digit == False:
                if letter == '0':
                    print("invalid plate")
                    break
                first_digit = True
            print("Valid")
            break

main()

# must start with atleast two letters done
# max 6 min 2 done
# numbers must come at the end done
# first number cannot be 0 done
# no puncuation marks or spaces
