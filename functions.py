numbers = [100,200,300,400,500]
def calculate(numbers): 
  if len(numbers)== 0:
    return 0
  total = 0
  for number in numbers:
    total = total + number
    
  average = total / len(numbers)

  return average

answer = calculate([100,200,300,400,500])
print(answer)
    