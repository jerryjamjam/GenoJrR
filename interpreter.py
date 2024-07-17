def main():
    x = float(input("What is x? "))
    y = " " + input("What is y? ") + " "
    z = float(input("What is z? "))

    if y == " - ":
        print("{:.1f}".format(x - z))
    elif y == " + ":
        print("{:.1f}".format(x + z))
    elif y == " / ":
        print("{:.1f}".format(x / z))
    else:
        print("{:.1f}".format(x * z))

main()
