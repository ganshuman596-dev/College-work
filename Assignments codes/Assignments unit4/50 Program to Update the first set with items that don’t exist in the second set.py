'''50. Program to Update the first set with items that don't exist in the second set'''

stu1 = {"Anshuman", "Anshul", "Arav", "Viraj"}
stu2 = {"Sarthak", "Karan", "Sarthak", "Pratap"}
items_update = ["Ketan", "Sarthak", "Pratap", "Sahil"]
for i in items_update:
    if i not in stu2:
        stu1.add(i)
print("Upadted set:", stu1)