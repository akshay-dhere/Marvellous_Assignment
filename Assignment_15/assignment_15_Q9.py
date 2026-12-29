from functools import reduce

def get_product(numbers):
    return reduce(lambda a, b: a * b, numbers)

def main():
    numbers = [1, 2, 3, 4, 5]
    result = get_product(numbers)
    print("Product:", result)

if __name__ == "__main__":
    main()