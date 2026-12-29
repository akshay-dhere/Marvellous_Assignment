from functools import reduce


def get_minimum(numbers):
    return reduce(lambda x, y: x if x < y else y, numbers)


def main():
    numbers = [10, 50, 20, 80, 30]

    result = get_minimum(numbers)

    print("Minimum element:", result)


if __name__ == "__main__":
    main()