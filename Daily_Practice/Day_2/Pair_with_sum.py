
def main():
    data=[2,7,3,4,6,3]
    target=9
    pair=[]
    print(data)

    for i in range(len(data)):
        for j in range(i+1,len(data)):
            if data[i]+data[j]==target:
                pair.append((data[i],data[j]))

    print("pair with sum",pair)

    

if __name__=="__main__":
    main()
