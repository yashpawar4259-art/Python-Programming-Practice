even=lambda no:(no%2==0)

squre=lambda no:no*no


def main():
    data=list()

    size=int(input("Enter Size Of the Number:"))
    print("Size Of The Numbre Is:",size)

    for i in range(size):
        no=int(input("Enter the List elements:"))
        data.append(no)

    print(data)

    evenNo=list(filter(even,data))
    print("Even Number Is :",evenNo)

    squreNO=list(map(squre,evenNo))
    print("Squre Number Is:",squreNO)


if __name__=="__main__":
    main()