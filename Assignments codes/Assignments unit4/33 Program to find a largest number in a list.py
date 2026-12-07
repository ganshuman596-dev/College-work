# 33. Program to find a largest number in a list

k = int(input("Enter the number of numbers you want to add in a list: "))
numbers = []
for _ in range(k):
    i = int(input("Enter the number: "))
    numbers.append(i)
largest = numbers[0]
for i in numbers:
    if i>largest:
        largest = i
print("Largest number:", largest)
