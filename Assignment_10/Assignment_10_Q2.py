def natural(no):
    sum = 0
    for i in range(1,no+1):
        sum = sum + i
    print("sum of natural no is : ",sum)
        

def main():
    value = int(input("Enter a number : "))
    natural(value)

if __name__ == "__main__":
    main()