
def main():
    data=[2,10,5,2,3,4,8]
    target=10
    pair=[]
    print(data)

    for i in range(len(data)):
        for j in range(i+1,len(data)):
            if data[i]*data[j]==target:
                pair.append((data[i],data[j]))

    print("pair with mul",pair)

    

if __name__=="__main__":
    main()
