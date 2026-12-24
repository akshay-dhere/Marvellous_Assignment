def cube(no):
   return no * no * no
   
    
def main():
    value = int(input("Enter the  number : "))

    ans = cube(value)

    print("cube is : ",ans)

if __name__ == "__main__":
    main()