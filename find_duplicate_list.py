
def duplicate(elements):
    

    for i in range(len(elements)):
        count = 0
        

        for j in range(len(elements)):
                if elements[j] == elements[i]:
                    count=count+1

        if count>1:
            print("duplicte is :",elements[i],"Count:",count)
        
def main():
    data=list()

    size=int(input("Enter Size of list:"))

    for i in range(size):
        no=input("Enter Elemnets Of Size:")
        data.append(no)

    print(data)

    duplicate(data)
   

    

if __name__=="__main__":
    main()