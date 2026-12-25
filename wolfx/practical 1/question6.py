def average(numbers):
    if len(numbers) == 0:
        return 0

    total = 0

    for i in numbers:
        total += i

    average = total / len(numbers)

    return average

listofnumbers = [1,2,3,4,5,6]

outcome = average(listofnumbers)

print("average of numbers is: ", outcome)