def square(no):
   return no * no
   
    
def main():
    value = int(input("Enter the  number : "))

    ans = square(value)

    print("Square is : ",ans)

if __name__ == "__main__":
    main()