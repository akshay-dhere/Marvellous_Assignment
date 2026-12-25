def palindrome(no):
    if no >= 1:
        count = 0
        while (no  != 0):
            nno = no % 10
            count = count * 10 + nno
            no = no // 10
            
        return count
    else:
        print("Enter valid number ")

def main ():
    value = int(input("Enter the element : "))
    Ans = palindrome(value)

    if (Ans == value ):
        print("Number palindrome")
    else:
        print("Number is not palindrome ")
if __name__ == "__main__":
    main()