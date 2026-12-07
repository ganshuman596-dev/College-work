# 29. Program to create and view elements of a tuple 

count = int(input("Enter number of elements: "))
t = []
for _ in range(count):
    i = input("Enter the element: ")
    t.append(i)
t = tuple(t)
print(t)