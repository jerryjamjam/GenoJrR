from fractions import Fraction

while True:
    try:
        iinput = input("Fraction: ")
        if iinput.count('/') != 1:
            raise ValueError
        numerator, denominator = iinput.split('/')
        if not (numerator.isdigit() and denominator.isdigit()):
            raise ValueError
        numerator = int(numerator)
        denominator = int(denominator)
        if numerator >= denominator:
            raise ValueError
        fraction = Fraction(numerator, denominator)
        guage = Fraction(1)
        percentage = round(float(fraction / guage) * 100)
        if percentage >= 99:
            print("F")
        elif percentage <= 1:
            print("E")
        else:
            print (f"{percentage}%")
        break
    except ValueError:
        print("Please input a fraction")


