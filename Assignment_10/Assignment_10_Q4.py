def even(no):
    no = no // 2
    for i in range (1,no+1):
        print(i * 2)
        

def main():
    value1 = int(input("Enter a number : "))
    even(value1)

if __name__ == "__main__":
    main()