def prime(no):
    if no >= 1:
        count = 0
        for i in range(1,no+1):
            if no % i == 0:
                count = count +1
        return count
    else :
        print("Enter valid number")

def main ():
    value = int(input("Enter the element : "))
    ans = prime(value)

    if ans == 2:
        print(" Prime number")
    else:
        print("Number is not prime")

if __name__ == "__main__":
    main()