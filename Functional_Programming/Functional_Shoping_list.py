from functools import reduce
prouct_Select=lambda no:no>500

prduct_disscount=lambda no:no*0.10

prouct_add=lambda no1,no2:no1+no2


def main():
    data=[550,450,600,800,655,900]

    print(data)

    productselect=list(filter(prouct_Select,data))
    print("products Grateer 500 rs:",productselect)

    discount=list(map(prduct_disscount,productselect))
    print("Toatal Disscount:",discount)

    addproduct=reduce(prouct_add,discount)
    print("toatal Amount:",addproduct)
 

if __name__=="__main__":
    main()