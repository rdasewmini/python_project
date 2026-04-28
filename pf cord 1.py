
print("cement=4000,soil=20000,steel=1500,wire=8000")

tot=0
conti = int(input("enter 1 to continue 0 to exit"))
while conti == 1:
    item_prime = float(input("enter the ptice of item"))
    qty=int(input("enter quantity"))
    tot=tot+item_price*qty
    conti = int(input("enter 1 to continue 0 to exit"))
print("total bill is",tot)

if tot>100000:
    tot=t0t*0.95
print("total bill is",tot)
