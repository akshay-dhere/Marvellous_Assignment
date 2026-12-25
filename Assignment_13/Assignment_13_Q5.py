def grade(marks):
    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")
    elif marks >= 50:
        print("Second Class")
    else:
        print("Fail")


def main():
    marks = int(input("Enter your marks: "))
    grade(marks)


if __name__ == "__main__":
    main()