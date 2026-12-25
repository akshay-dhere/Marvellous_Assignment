def factorial(no):
    count = 0 
    for i in range(1,no):
        if no % i == 0:
            count += i
    return count 

def main():
    value = int(input("Enter the element : "))
    ans = factorial(value)

    if (ans == value):
        print("Number is perfect")
    else:
        print("number is not perfect")

if __name__ == "__main__":
    main()