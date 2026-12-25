def sumOfDigit(no):
    if no >= 1:
        count = 0
        while (no  != 0):
            nno = no % 10
            no = no // 10
            count += nno
            
        return count
    else:
        print("Enter valid number ")

def main ():
    value = int(input("Enter the element : "))
    Ans = sumOfDigit(value)

    print(Ans)

if __name__ == "__main__":
    main()