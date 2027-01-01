
def main():
    data=[1,2,3,4,5,6,7,8,55]
    print(data)
    maximum=data[0]
    minimum=data[0]
    
    for no in data:
        if no> maximum:
            maximum=no
        if no<minimum:
            minimum=no

    print("maximum Number Is:",maximum)
    print("Minimum Number Is:",minimum)


if __name__=="__main__":
    main()