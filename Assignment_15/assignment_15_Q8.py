def get_numbers(numbers):
    return list(filter(lambda no: no % 3 == 0 and no % 5 == 0, numbers))


def main():
    numbers = [10, 15, 20, 30, 45, 60, 75]

    result = get_numbers(numbers)

    print("Numbers divisible by 3 and 5:", result)


if __name__ == "__main__":
    main()