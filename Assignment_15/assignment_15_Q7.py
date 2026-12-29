def get_strings(words):
    return list(filter(lambda word: len(word) > 5, words))


def main():
    words = ["Python", "Java", "Programming", "SQL", "Developer"]

    result = get_strings(words)

    print("Strings having length greater than 5:", result)


if __name__ == "__main__":
    main()