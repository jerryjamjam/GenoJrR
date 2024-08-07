from fractions import Fraction

while True:
    try:
        userinput = input("Fraction: ")
        fraction = Fraction(userinput)
        if fraction > 1:
            raise ValueError
        percentage = round(float(fraction) * 100)
        if percentage >= 99:
            print("F")
        elif percentage <= 1:
            print("E")
        else:
            print (f"{percentage}%")
        break
    except ValueError:
        print("Please input a fraction")
    except ZeroDivisionError:
        print("Please input a fraction")


