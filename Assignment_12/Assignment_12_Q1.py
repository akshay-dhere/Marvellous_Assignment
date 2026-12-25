def vowel(no):
    lis = ["a","e","i","o","u","A","E","I","O","U"]
    if no in lis:
        return True
    else:
        return False
   
   
    
def main():
    value = (input("Enter the  character : "))

    ans = vowel(value)
    if (ans == True):
        print("char is vowel")
    else:
        print("char is not vowel")
if __name__ == "__main__":
    main()