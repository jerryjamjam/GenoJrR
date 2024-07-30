def main():
    amount_due = 50
    while amount_due > 0:
        coin_in = int(input("Insert Coin: "))
        if coin_in in [25, 10, 5]:
            amount_due = amount_due - coin_in
        while amount_due == 0:
            print("Change Owed: 0")
            break
        else:
            print(f"Amount Due: {amount_due}")
main()


