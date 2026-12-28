from functools import reduce

Longest_string=lambda a,b:a if len(a)>len(b) else b

def main():
    data=list()
    size=int(input("Enter The Size Of list:"))

    for i in range (size):
        no=input("enter the elements in list:")
        data.append(no)

    print(data)

    Lstring=reduce(Longest_string,data)
    print("Longest  Is:",Lstring)
if __name__=="__main__":
    main()