import inflect

def main():
    p = inflect.engine()
    names = []
    while True:
        try:
            name = input("Name: ").strip()
            if name.isalnum():
                names.append(name)
        except EOFError:
            break
        output = p.join(names)
    print(f"\nAdieu, adieu, to {output}")

    #prompt the user for names one line at a time until crtl d
    #assume atleast one name
    #if 2 names input seperate with and
    #if 3+ names input then n names with n-1 commas and one 'and' seperating the last name

main()
