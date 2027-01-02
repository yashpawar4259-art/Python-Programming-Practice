def move_to(elements):

    zero = []
    result = []
    count = 0

    for i in range(len(elements)):

        if elements[i] == 0:
            zero.append(elements[i])
            count =count+ 1

        else:
            result.append(elements[i])

    result.extend(zero)

    print("Total Zero:", count)
    print("Final List:", result)


def main():
    data = [1, 0, 2, 3, 0, 4, 0, 5]
    print("Original List:", data)

    move_to(data)


if __name__ == "__main__":
    main()