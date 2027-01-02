def main():
    data=[11,11,45,81,11,3,4,7,8,8,7]

    duplicate=[]

    print(data)

    for i in range(len(data)):
        count=0
        for j in range(len(data)):
            if data[i]==data[j] :
                count=count+1

        if count>1 and  data[i] not in duplicate:
            duplicate.append(data[i])


    print("duplicate data",duplicate)

if __name__=="__main__":
    main()