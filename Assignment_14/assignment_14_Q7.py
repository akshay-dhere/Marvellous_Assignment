div_by_5 = lambda no: no % 5 == 0

def main():
    no = int(input("Enter a number: "))
    print(div_by_5(no))

if __name__ == "__main__":
    main()