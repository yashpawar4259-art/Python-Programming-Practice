from functools import reduce
squre=lambda no:no*no

Sum=lambda no1,no2:no1+no2


def main():
    data=list()

    size=int(input("Enter Size Of the Number:"))
    print("Size Of The Numbre Is:",size)

    for i in range(size):
        no=int(input("Enter the List elements:"))
        data.append(no)

    print(data)

    Squreno=list(map(squre,data))
    print("Squre Number Is :",Squreno)

    Addition=reduce(Sum,Squreno)
    print("Addition:",Addition)




if __name__=="__main__":
    main()