def get_odds(numbers):
    return list(filter(lambda no: no % 2 != 0, numbers))

def main():
    numbers = [1, 2, 3, 4, 5, 6]
    result = get_odds(numbers)
    print("Odd numbers:", result)

if __name__ == "__main__":
    main()