import cs50

height = cs50.get_int("Height? ")

if height < 0 or height > 8:
        print("Invalid height, please input 1-8")
        exit()
for i in range(height):
    for j in range(height - i - 1):
        print(" ", end="")
    for k in range(i + 1):
         print("#", end="")
    print("  ", end="")
    for m in range(i + 1):
         print("#", end="")
    print()




