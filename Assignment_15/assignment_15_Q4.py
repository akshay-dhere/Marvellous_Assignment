from functools import reduce

def get_addition(numbers):
    return reduce(lambda a, b: a + b, numbers)

def main():
    numbers = [1, 2, 3, 4, 5]
    result = get_addition(numbers)
    print("Addition:", result)

if __name__ == "__main__":
    main()