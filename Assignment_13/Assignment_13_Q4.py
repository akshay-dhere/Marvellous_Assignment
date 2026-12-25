def binary(no):
    count = ""

    while (no != 0):
        noo = no % 2
        count = str(noo) + count
        no = no // 2

    return count

def main():
    value = int(input("Enter the element : "))

    ans = binary(value)

    print("Binary equivalent is : ", ans)

if __name__ == "__main__":
    main()