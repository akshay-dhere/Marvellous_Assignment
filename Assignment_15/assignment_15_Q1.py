def get_squares(numbers):
    return list(map(lambda no: no * no, numbers))

def main():
    numbers = [1, 2, 3, 4, 5]
    result = get_squares(numbers)
    print("Squares:", result)

if __name__ == "__main__":
    main()