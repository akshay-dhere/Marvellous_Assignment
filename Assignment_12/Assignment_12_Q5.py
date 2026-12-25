def anu(no):
    for i in range(no,0,-1):
        print(i, end = " ")
    

def main():
    value = int(input("Enter the number : "))

    anu(value)

    
if __name__ == "__main__":
    main()