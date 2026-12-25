
size=int(input("HOW MANY NUMBERS DO WANT TO ENTER :"))

list=[]
for i  in range (size):
    n=int(input("ENTER LIST OF  NUMBERS {i}"))
    list.append(n)
    print(list)


    def average(list):
     total=sum(list)
     size=len(list)
     print(total/size)
average(list)

 