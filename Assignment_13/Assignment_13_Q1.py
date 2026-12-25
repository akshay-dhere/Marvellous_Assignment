def areaRec(length,width):

   area_of_rec = length * width
   return area_of_rec
   
    
def main():
    value = int(input("Enter the  length : "))
    value2 = int(input("Enter the width :"))

    ans = areaRec(value,value2)

    print("area of rectangle is  is : ",ans)

if __name__ == "__main__":
    main()