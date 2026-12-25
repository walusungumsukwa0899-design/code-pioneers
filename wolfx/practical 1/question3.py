marks = float(input("Enter the number: "))

if marks >= 75 and marks <= 100:
    print("Distinction")
elif marks >= 50 and marks <= 74:
    print("Pass")
elif marks < 50 and marks >0:
    print("fail")
else:
    print("Invalid marks. please enter marks between 0 and 100")
