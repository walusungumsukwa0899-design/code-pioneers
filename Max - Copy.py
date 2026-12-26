prices = [100,200,300,400,500]
for i in prices:
  total = prices[0] + prices[1] + prices[2] + prices[3] + prices[4]
print(total)
max = prices[0]
for i in prices:
 if i > max :
  max = i
print(max)
 