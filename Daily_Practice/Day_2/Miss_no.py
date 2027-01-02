def missing(elements):

    for i in range(1,11):
        if i not in elements:
            print(i)


def main():
    data=[1,2,3,5,6,7,8,10]
    print(data)

    missing(data)


if __name__=="__main__":
    main()