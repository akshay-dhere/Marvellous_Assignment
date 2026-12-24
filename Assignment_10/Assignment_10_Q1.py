def mulTable(no):
    for i in range(1,11,1):
        print(no * i)

def main():
    value = int(input("Enter the number : "))

    mulTable(value)
    

if __name__ == "__main__":
    main()