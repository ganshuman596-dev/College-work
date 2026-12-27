'''53. Program to Remove items from set1 that are not common to both set1 and set2'''

stu1 = {"Anshuman", "Anshul", "Arav", "Viraj"}
stu2 = {"Sarthak", "Anshul", "Raman", "Anshuman"}
same_elements = stu1.intersection(stu2)
for i in same_elements:
    stu1.discard(i)
print("Updated set:", stu1)