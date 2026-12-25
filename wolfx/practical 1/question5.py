prices = [100, 200, 300, 400, 500]
total = 0
highest = prices[0]

for i in prices:
    total += i

    if i > highest:
        highest = i

print("Total: ", total)
print("Highest: ", highest)