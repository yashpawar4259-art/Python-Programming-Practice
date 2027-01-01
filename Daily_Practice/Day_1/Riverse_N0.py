def main():
    no=int(input("Enter The Number:"))
    riv=0

    while no>0:
        digit=no %10
        riv=riv*10+digit
        no=no//10

    print("riverse no:",riv)



if __name__=="__main__":
    main()