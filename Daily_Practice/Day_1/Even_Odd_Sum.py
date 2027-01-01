

def main():
    data=[1,2,3,4,5,6,7,8,55]
    print(data)
    count=0
    count1=0

    evensum=0
    oddsum=0

    for no in data:
        if no%2==0:
            evensum=evensum+no
            count=count+1
            
        else:
            oddsum=oddsum+no
            count1=count1+1
            
            
    print("Even Sum is",evensum)
    print("Number of even are",count)

    print("odd Sum is",oddsum)
    print("Number of odd are",count1)

            


if __name__=="__main__":
    main()