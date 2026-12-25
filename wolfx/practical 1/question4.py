number = int(input("Enter a number: "))

print("Multiplication of ", number, " is: ")
for i in range(1, 13):
    result = number * i
    print(i,".",number, "*",i," = ",result)