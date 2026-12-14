def simpleinterst(v1,v2,v3):
    result=0
    result=v1+v2+v3/100
    return result

    

def main():
    a=int(input("Enter principle value:"))
    b=int(input("Enter Rate value"))
    c=int(input("Enter Time value"))

    ans=simpleinterst(a,b,c)
    print("toatal simple interst",ans)

    
    

if __name__=="__main__":
    main()
