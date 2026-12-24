def fact(no):
    mul = 1
    for i in range(1,no+1):
        mul = mul * i
    print("Factorial is : ",mul)
        

def main():
    value1 = int(input("Enter a number : "))
    fact(value1)

if __name__ == "__main__":
    main()