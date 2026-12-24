price={}
n=int(input("HOW MANY ITEMS DO YOU WANT TO ENTER "))
for i in range(n):
 key=input("ENTER THE NAMES     :")
 value=int(input("ENTER THE AGE :"))
 price[key]=value

 
 print(price[key])