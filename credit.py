import re

while True:
    cardnumber = input("Card Number: ")
    cardnumber = re.sub("-", "", cardnumber)
    if len(cardnumber) in [13, 15, 16]:
        number_convert = str(cardnumber)
        reversed_num = cardnumber[::-1]
    sum = 0
    for i in range(0, len(cardnumber), 2):
            digit = int(cardnumber[i])
            digit = digit * 2
            if digit > 9:
                digit = digit - 9
            sum = sum + digit
    if sum % 10 != 0:
            print("Not Valid")
    first2 = int(cardnumber[:2])
    if first2 == 34 or first2 == 37:
        print("AMEX")
    if first2 >= 51 and first2 <= 55:
        print("Mastercard")
    if int(cardnumber[0]) == 4:
        print("Visa")
    break
