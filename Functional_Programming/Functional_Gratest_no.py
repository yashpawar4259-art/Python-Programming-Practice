from functools import reduce

Gratestno=lambda no1,no2:no1 if no1>no2 else no2

def main():
    data=list()
    size=int(input("Enter The Size Of list:"))

    for i in range (size):
        no=int(input("enter the elements in list:"))
        data.append(no)

    print(data)

    GratesNo=reduce(Gratestno,data)
    print("Gratest Number Is:",GratesNo)
if __name__=="__main__":
    main()