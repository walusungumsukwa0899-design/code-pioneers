collection = {"phone" : 20000, " charger ": 5000, " pods: ": 15000}

searchitem = input("Name the item to be searched: ")

if searchitem in collection:
    print("The price of ", searchitem, " is ",collection[searchitem])
else:
    print("Item not found")