# 34. Program to find the second largest number in the list

l = [21, 32, 58, 65, 41]
largest = l[0]
second_largest = l[0]
for i in l:
    if i>largest:
        largest = i
for i in l:
    if second_largest<i<largest:
        second_largest = i
print("Second Largest:", second_largest)