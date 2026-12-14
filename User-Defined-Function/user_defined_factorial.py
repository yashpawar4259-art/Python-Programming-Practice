def fact(value1):
    if(value1<0):
        return "negative no not allowed"
    
    result=1
    for i in range(1,value1+1):
        result*=i
    return result

   
def main():
    No1=int(input("Enter first No:"))
    
    ans=fact(No1)
    print("value",ans)




if __name__=="__main__":
    main()