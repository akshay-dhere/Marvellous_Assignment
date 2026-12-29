def count_even(numbers):
    return len(list(filter(lambda no: no % 2 == 0, numbers)))


def main():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]

    result = count_even(numbers)

    print("Count of even numbers:", result)


if __name__ == "__main__":
    main()