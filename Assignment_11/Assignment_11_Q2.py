def count(no):
    if no >= 1:
        count = 0
        while (no  != 0):
            no = no // 10
            count += 1
        return count
    else:
        print("Enter valid number ")

def main ():
    value = int(input("Enter the element : "))
    Ans = count(value)

    print(Ans)

if __name__ == "__main__":
    main()