odd = lambda no: no % 2 != 0

def main():
    no = int(input("Enter a number: "))
    print(odd(no))

if __name__ == "__main__":
    main()