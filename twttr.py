def main():
    string = input("What do you have to say? ")
    string = [letter for letter in string if letter not in ['A', 'E', 'I', 'O', 'U', 'a', 'e', 'i', 'o', 'u']]
    joined = "".join(string)
    print(joined)
main()
