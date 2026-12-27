'''49. Program to Add a list of elements to a set'''

fruits_list = ["Apple", "Pear", "Banana", "Mango"]
fruits_set = set()
for fruit in fruits_list:
    fruits_set.add(fruit)
print("New set:", fruits_set)