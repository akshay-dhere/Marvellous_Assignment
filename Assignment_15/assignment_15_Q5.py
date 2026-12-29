from functools import reduce

def get_maximum(numbers):
    return reduce(lambda a, b: max(a, b), numbers)

def main():
    numbers = [10, 45, 23, 89, 12]
    result = get_maximum(numbers)
    print("Maximum:", result)

if __name__ == "__main__":
    main()