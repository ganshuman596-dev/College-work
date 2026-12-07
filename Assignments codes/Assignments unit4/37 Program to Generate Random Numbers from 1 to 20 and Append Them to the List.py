# 37. Program to Generate Random Numbers from 1 to 20 and Append them to the List

import random
rnums = []
count = int(input("Enter how many numbers you want to generate: "))
for _ in range(count):
    rnum = random.randint(1,20)
    rnums.append(rnum)
print("List of generated random numbers:", rnums)