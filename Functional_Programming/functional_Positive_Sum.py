from functools import reduce
postive=lambda no:(no>0)

Sum=lambda no1,no2:no1+no2


def main():
    data=list()

    size=int(input("Enter Size Of the Number:"))
    print("Size Of The Numbre Is:",size)

    for i in range(size):
        no=int(input("Enter the List elements:"))
        data.append(no)

    print(data)

    Positveno=list(filter(postive,data))
    print("Psitive Number Is :",Positveno)

    Addition=reduce(Sum,Positveno)
    print("Addition:",Addition)




if __name__=="__main__":
    main()