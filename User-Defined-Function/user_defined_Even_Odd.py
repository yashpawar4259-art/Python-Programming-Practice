def checkevenodd(value):
    if(value%2==0):
        print("Number is Even:")
    else:
        print("Number is Odd")




def main():
    No=int(input("Enter No:"))
    result=checkevenodd(No)


if __name__=="__main__":
    main()