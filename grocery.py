
def main():
    items = []
    while True:
        try:
            items.append(input(""))
        except EOFError:
            break
    items = sorted(items)
    for i, item in enumerate(items, start = 1):
        print(f"{i} {item.upper()}")
main()

