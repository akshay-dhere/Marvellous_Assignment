def ari(no1,no2):
    sum = no1 + no2
    sub = no1 - no2
    mul = no1 * no2
    div = no1 / no2
    print("Addition :",sum)
    print("Subtraction : ",sub)
    print("Multiplication : ",mul)
    print("Division : ",div)
    
   
    
def main():
    value1 = int(input("Enter the  number : "))
    value2 = int(input("Enter the  number : "))

    ari(value1,value2)

if __name__ == "__main__":
    main()