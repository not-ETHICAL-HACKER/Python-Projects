'''import csv

def accept():
    with open ("sales.csv","w",newline="") as fh:
        writer=csv.writer(fh)
        writer.writerow(["product_id","product_name","quantity_sold","price"])
        n=int(input("enter a number of products:"))
        for i in range(n):
            product_id=input("enter product id:")
            product_name=input("enter product name:")
            quantity_sold=int(input("enter quantity sold:"))
            price=float(input("enter price:"))
            writer.writerow([product_id,product_name,quantity_sold,price])

def calculate_total_sales():
    with open("sales.csv","r") as fh:
        reader=csv.reader(fh)
        next(reader)
        total_sales=0
        for row in reader:
            quantity_sold=int(row[2])
            price=float(row[3])
            total_sales+=quantity_sold*price
    print("Total sales amount:",total_sales)
                      
accept()
calculate_total_sales()
'''
'''def add():
    c=1
    d=1
    while(c<9):
        c=c+2
        d=d*c
    print(d,end="&")
    return c
    
print(add(),end="*")'''
'''y=8
def up():
    y=y+2
    print(y)
up()'''    
l=[200,456,300,100,3476]
def sort_list(l):
    for i in l:
        if i[-1]==0:
            s+=1
    print(s)
s=0
sort_list(l)            