def areacircle(rad):

   area_of_circle = 3.14 * rad * rad
   return area_of_circle
   
    
def main():
  
    value2 = int(input("Enter the radius of circle :"))

    ans = areacircle(value2)

    print("area of circle  is : ",ans)

if __name__ == "__main__":
    main()