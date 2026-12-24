def ChkGreater(no1,no2):
    if(no1 > no2):
        return True
    else:
        return False
    
def main():
    value1 = int(input("Enter the 1st number : "))
    value2 = int(input("Enter the 2nd number : "))

    ans = ChkGreater(value1,value2)

    if(ans == True):
        print(value1," is greate")
    else:
        print(value2," is grater")

if __name__ == "__main__":
    main()