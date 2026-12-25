def factorial(no):
    lis = []
    for i in range(1,no+1):
        if no % i == 0:
            lis.append(i)
    print(lis)

def main():
    value = int(input("Enter the element : "))
    factorial(value)

if __name__ == "__main__":
    main()