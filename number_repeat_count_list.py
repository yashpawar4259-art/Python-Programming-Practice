
def frequncy(elements):

    for i in range(len(elements)):

        flag = 0

        for k in range(i):
            if elements[i] == elements[k]:
                flag = 1
                break

        if flag == 0:

            count = 0

            for j in range(len(elements)):
                if elements[j] == elements[i]:
                    count += 1

            print(elements[i], "=", count) 

def main():
    data=list()

    size=int(input("Enter Size of list:"))

    for i in range(size):
        no=input("Enter Elemnets Of Size:")
        data.append(no)

    print(data)

    repeat=frequncy(data)
    print(repeat)

    

if __name__=="__main__":
    main()