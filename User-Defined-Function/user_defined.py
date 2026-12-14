def add(value1,value2):
    result=0
    result=value1+value2
    return result

def sub(value1,value2):
    result=0
    result=value1-value2
    return result

def mul(value1,value2):
    result=0
    result=value1*value2
    return result

def div(value1,value2):
    result=0
    result=value1/value2
    return result

def main():

    no1=int(input("Enter First Number:"))
    no2=int(input("Enter Second Number:"))


    Ans=add(no1,no2)
    print("Addition",Ans)

    Ans=sub(no1,no2)
    print("Substraction",Ans)

    Ans=mul(no1,no2)
    print("Multiplicaton",Ans)

    Ans=div(no1,no2)
    print("Division",Ans)


if __name__=="__main__":
    main()