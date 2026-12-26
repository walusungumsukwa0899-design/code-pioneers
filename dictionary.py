prices = {
    "pen":500, 
    "milk": 2500, 
    "bag": 10000
}
item = input("Enter an item:")
if item in prices:
 print(prices[item])

else:
 print("not found")