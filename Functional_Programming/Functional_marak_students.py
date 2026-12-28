from functools import reduce

Student_marak=lambda no:no>=35

Studentbounce=lambda no:no+5

toatal_maraks=lambda no1,no2:no1+no2


def main():
    data=list()

    size=int(input("Enter Size OF Student"))
    print("Size Of Student Is:",size)

    for i in range(size):
        no=int(input("Enter The Marks Of Student:"))
        data.append(no)

    print(data)

    pass_student=list(filter(Student_marak,data))
    print("Passed Student Marks:",pass_student)

    bounceM=list(map(Studentbounce,pass_student))
    print("Bounce Student Marks:",bounceM)

    toatladd=reduce(toatal_maraks,bounceM)
    print("Toatal Addition:",toatladd)
    



if __name__=="__main__":
    main()