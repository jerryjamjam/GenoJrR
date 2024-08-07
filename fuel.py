from fractions import Fraction

try:
    input = input("Fraction: ")
    fraction = Fraction(input)
    guage = Fraction(1)
    percentage = (fraction / guage) * 100
    if percentage == 100:
        print("F")
    elif percentage < 1:
        print("E")
    else:
        print (f"{percentage}%")

except ValueError:
    print("Please input a fraction")


