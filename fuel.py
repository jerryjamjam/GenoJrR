from fractions import Fraction

while True:
    try:
        input = int(input("Fraction: "))
        numerator, denominator = input.split('/')
        if not (numerator.isdigit() and denominator.isdigit()):
            raise ValueError ("Please input a fraction")
        fraction = Fraction(input)
        guage = Fraction(1)
        percentage = round(float(fraction / guage) * 100)
        if percentage >= 99:
            print("F")
        elif percentage <= 1:
            print("E")
        else:
            print (f"{percentage}%")

    except ValueError:
        print("Please input a fraction")


