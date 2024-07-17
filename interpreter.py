def main():
    while True:
        try:
            x = float(input("What is x? "))
            break
        except ValueError:
            print("please choose valid number")
    y = " " + input("What is y? ") + " "
    while True:
        try:
            z = float(input("What is z? "))
            break
        except ValueError:
            print("please choose valid number")

    if y == " - ":
        print("{:.1f}".format(x - z))
    elif y == " + ":
        print("{:.1f}".format(x + z))
    elif y == " / ":
        print("{:.1f}".format(x / z))
    elif y == " * ":
        print("{:.1f}".format(x * z))
    else:
        print("please choose valid operator")
main()
