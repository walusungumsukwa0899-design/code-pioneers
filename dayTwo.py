# 1. Name and age in 5 years
print("--- Question 1 ---")
name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"{name}, in 5 years you will be {age + 5}.")

# 2. Even or odd
print("--- Question 2 ---")
number = int(input("Enter a number: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# 3. Grade from a mark
print("--- Question 3 ---")
mark = float(input("Enter a mark (0 to 100): "))
if mark < 0 or mark > 100:
    print("Invalid mark")
elif mark >= 75:
    print("Distinction")
elif mark >= 50:
    print("Pass")
else:
    print("Fail")

# 4. Multiplication table
print("--- Question 4 ---")
n = int(input("Which times table? "))
for i in range(1, 13):
    print(f"{n} x {i} = {n * i}")

# 5. Total and highest without sum() or max()
print("--- Question 5 ---")
prices = [250, 1200, 800, 450, 600]
total = 0
highest = prices[0]
for price in prices:
    total = total + price
    if price > highest:
        highest = price
print("Total:", total)
print("Highest:", highest)

# 6. Average of a list
print("--- Question 6 ---")


def average(numbers):
    if len(numbers) == 0:
        return 0
    total = 0
    for x in numbers:
        total = total + x
    return total / len(numbers)


print(average([10, 20, 30]))  # 20.0
print(average([]))            # 0

# 7. Dictionary of items and prices
print("--- Question 7 ---")
items = {"bread": 1500, "milk": 1200, "sugar": 2500}
item = input("Enter an item name: ").strip().lower()
if item in items:
    print("Price:", items[item])
else:
    print("Not found")
