import sys 

value = input("Enter a value : ")

print("Data type : ",type(value))
print("Memory address : ",id(value))
print("Size in bytes : ",sys.getsizeof(value))